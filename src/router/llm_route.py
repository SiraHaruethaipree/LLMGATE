from src.llm.llm_api_manager import set_model, initialize_model, get_current_model, current_model_info
from src.llm.llm_caller import LLMCaller
from src.config.setting_config import settings
from fastapi import APIRouter, HTTPException, status
from typing import Dict, Any, Union
from pydantic import BaseModel
from src.log.logger import logger
import os
import sys

class ModelChangeInput(BaseModel):
    """Defines the expected structure of the /model/change POST request body."""
    model_path: str = "typhoon2.5-qwen3-4b-gguf"
    context_size: int = 512
    
llm_router = APIRouter()
    
@llm_router.post("/model/change", status_code=status.HTTP_200_OK)
def load_new_model(model_data: ModelChangeInput):
    """
    Dynamically loads a new model into memory, replacing the current one.
    
    This function should be called before generation if a different model is desired.
    """
    
    new_model_path = model_data.model_path
    new_context_size = model_data.context_size

    logger.info(f"\n--- Attempting to load new model: {new_model_path} ---")

    # 1. Check if the file/directory exists
    full_path = os.path.join(settings.MODEL_ROOT_DIR, new_model_path)
    if not os.path.exists(full_path):
        raise HTTPException(
            status_code=404, 
            detail=f"Model path not found: {full_path}"
        )

    # 2. Try to initialize the new model
    try:
        new_model = initialize_model(new_model_path, new_context_size) # Use imported function
        
        # 3. Successful load: release old resources and update global state
        old_model = get_current_model() # Get old model for cleanup
        if old_model:
            del old_model 
        import gc; gc.collect()

        set_model(new_model) # Use imported function
        
        return {
            "status": "success",
            "message": "Model reloaded successfully.",
            "new_model": current_model_info # Use imported variable
        }

    except Exception as e:
        # If loading fails, the old model remains active (or None if it was the first load)
        logger.info(f"Model change failed: {e}", file=sys.stderr)
        raise HTTPException(
            status_code=500,
            detail=f"Failed to load the new model: {e}"
        )
        
#list model in hf_model folder
@llm_router.get("/model/list", response_model=Dict[str, Any])
def list_models():
    """
    API endpoint to list available models in the hf_model directory.
    """
    import os

    model_directory = "hf_model"
    try:
        models = [name for name in os.listdir(model_directory) if os.path.isdir(os.path.join(model_directory, name))]
        return {"available_models": models}
    except Exception as e:
        logger.info(f"Error listing models: {e}")
        raise HTTPException(status_code=500, detail="Internal server error while listing models.")
    
#get the current model info
@llm_router.get("/model/current", response_model=Dict[str, Any])
def get_current_model_info():
    """API endpoint to get information about the currently loaded model."""
    if get_current_model() is None: # Use imported function
        raise HTTPException(status_code=503, detail="No model is currently loaded.")
    
    return {
        "current_model": current_model_info # Use imported variable
    }