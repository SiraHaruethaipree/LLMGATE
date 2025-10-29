from src.llm.llm_api_manager import get_current_model
from src.llm.llm_caller import LLMCaller
from fastapi import APIRouter, HTTPException, status
from llama_cpp import Llama
from typing import Dict, Any, Union
from pydantic import BaseModel
from src.log.logger import logger
import os
import sys

class ChatInput(BaseModel):
    """Defines the expected structure of the /generate POST request body."""
    text: str = "สวัสดวันจนทร์"
    
gen_router = APIRouter()

@gen_router.post("/generate", response_model=Dict[str, str])
def generate_text_api(chat_input: ChatInput):
    """
    API endpoint to generate text from the current loaded model.
    """
    
    custom_model = get_current_model()
    
    if custom_model is None:
        raise HTTPException(status_code=503, detail="Model is not loaded or initialized.")

    chat_input = chat_input.text

    if not chat_input.strip():
        raise HTTPException(status_code=400, detail="text cannot be empty.")

    # Generation parameters
    max_tokens = 120
    temperature = 0.1
    top_p = 0.1
    stop = ["Q", "\n"]

    try:
        # Logic depends on the model type
        if isinstance(custom_model, Llama):
            # Llama-cpp-python call
            model_output: Dict[str, Any] = custom_model(
                chat_input,
                max_tokens=max_tokens,
                temperature=temperature,
                top_p=top_p,
                echo=False,
                stop=stop,
            )
            generated_text = model_output["choices"][0]["text"].strip()
            
        elif isinstance(custom_model, LLMCaller): # 🔑 ADD LLMCaller check
            # LLMCaller call
            generated_text = custom_model.generate(
                chat_input=chat_input, max_length=max_tokens, temperature=temperature, top_p=top_p
            )
            
        else:
            raise RuntimeError("Current model instance is of an unsupported type.")

        return {"response": generated_text}

    except Exception as e:
        logger.info(f"Error during generation: {e}")
        raise HTTPException(status_code=500, detail="Internal server error during text generation.")