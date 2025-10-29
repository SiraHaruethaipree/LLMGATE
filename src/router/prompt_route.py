from src.prompt.config_state import get_current_system_prompt, set_current_system_prompt
from src.prompt.default_prompt import DEFAULT_SYSTEM_PROMPT
from fastapi import APIRouter, HTTPException, status
from typing import Dict, Any, Union
from pydantic import BaseModel

class SystemPromptInput(BaseModel):
    """Defines the expected structure for setting the system prompt."""
    prompt: str = DEFAULT_SYSTEM_PROMPT

prompt_router = APIRouter()

@prompt_router.get("/system_prompt", response_model=Dict[str, Any])
def get_system_prompt():
    """API endpoint to get the current system prompt."""
    return {"system_prompt": get_current_system_prompt()}

@prompt_router.post("/system_prompt", status_code=status.HTTP_200_OK)
def set_system_prompt(prompt_data: SystemPromptInput):
    """API endpoint to set a new system prompt."""
    set_current_system_prompt(prompt_data.prompt)
    return {
        "status": "success",
        "message": "System prompt updated successfully.",
        "new_system_prompt_length": len(prompt_data.prompt)
    }