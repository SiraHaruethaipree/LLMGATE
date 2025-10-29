from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel
from typing import Dict, Any
from src.llm.llm_api_cloud_manager import get_gemini_caller

chat_router = APIRouter()

class ChatPromptInput(BaseModel):
    """Defines the expected structure for a chat request."""
    prompt: str = "Explain what a vector database is in simple terms."
    # You could add other parameters here like temperature, max_tokens, etc.

@chat_router.post("/gemini", response_model=Dict[str, str])
def generate_gemini_response(input_data: ChatPromptInput):
    """
    API endpoint to generate a response using the Gemini model.
    """
    gemini_caller = get_gemini_caller()
    
    # Check if the caller instance exists
    if gemini_caller is None:
        raise HTTPException(
            status_code=500, 
            detail="Gemini service failed to initialize on startup."
        )

    prompt = input_data.prompt 
    
    try:
        # Call the generate method on the pre-loaded instance
        response_text = gemini_caller.generate(prompt)
        
        # The generate method already handles the 'API key not configured' case
        if response_text.startswith("Gemini model is not configured"):
            raise HTTPException(
                status_code=403,
                detail=response_text
            )
            
        return {"response": response_text}
        
    except Exception as e:
        print(f"Error during Gemini generation: {e}")
        # A 500 status means an error occurred during the API call itself (e.g., network error, key revoked)
        raise HTTPException(status_code=500, detail=f"Gemini API call failed: {e}")