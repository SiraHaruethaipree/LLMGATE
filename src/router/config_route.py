# config_route.py

from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel
from typing import Dict, List, Any
from src.config import secure_config

config_router = APIRouter()

# --- Pydantic Models ---
class ProviderCredentials(BaseModel):
    provider_name: str = "gemini"
    credentials: Dict[str, str] = {
        "api_key": "YOUR_API_KEY"
    }

# --- API Endpoints ---

@config_router.post("/", status_code=status.HTTP_201_CREATED, response_model=Dict[str, Any])
def add_or_update_provider(data: ProviderCredentials):
    """
    Add or update the credentials for a cloud LLM provider.
    The credentials dict is flexible.
    
    Example for Azure:
    {
        "provider_name": "azure_openai",
        "credentials": {
            "api_key": "YOUR_AZURE_KEY",
            "api_base": "https://your-endpoint.openai.azure.com/",
            "api_version": "2024-02-01"
        }
    }
    
    Example for Gemini:
    {
        "provider_name": "gemini",
        "credentials": {
            "api_key": "YOUR_GEMINI_KEY"
        }
    }
    """
    try:
        secure_config.set_provider_config(data.provider_name, data.credentials)
        return {
            "status": "success",
            "provider": data.provider_name,
            "configured_fields": list(data.credentials.keys())
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to set config: {e}")

@config_router.get("/", response_model=Dict[str, List[str]])
def list_providers():
    """Lists all currently configured provider names."""
    return {"providers": secure_config.list_configured_providers()}

@config_router.get("/{provider_name}", response_model=Dict[str, Any])
def get_provider_details(provider_name: str):
    """
    Gets SAFE, masked details for a single provider.
    This endpoint WILL NOT return the full API key.
    """
    try:
        return {
            "provider": provider_name,
            "details": secure_config.get_provider_info(provider_name)
        }
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

@config_router.delete("/{provider_name}", response_model=Dict[str, str])
def delete_provider(provider_name: str):
    """Deletes all credentials for a specific provider."""
    try:
        secure_config.delete_provider_config(provider_name)
        return {"status": "success", "message": f"Provider '{provider_name}' deleted."}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))