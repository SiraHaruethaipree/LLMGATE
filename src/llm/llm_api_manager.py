import os
from typing import Union, Dict, Any
from llama_cpp import Llama
from src.llm.llm_caller import LLMCaller
from src.config.setting_config import settings
from src.log.logger import logger

custom_model: Llama | None = None
current_model_info: Dict[str, Any] = {
    "name": "Default", 
    "type": "None", 
    "class": None, 
    "path": None  # <-- Added 'path'
}

def set_model(model_instance: Union[Llama, LLMCaller]):
    """Sets the initial model instance and updates info."""
    global custom_model, current_model_info
    custom_model = model_instance
    model_path = None
    
    if isinstance(model_instance, Llama):
        model_type = "GGUF (llama-cpp-python)"
        model_name = os.path.basename(model_instance.model_path)
        model_path = model_instance.model_path  # <-- Store the path
    elif isinstance(model_instance, LLMCaller):
        model_type = "HuggingFace (LLMCaller)"
        model_name = model_instance.model_name
        model_path = model_instance.model_name  # <-- Store the path
    else:
        model_type = "Unknown"
        model_name = "Unknown"

    current_model_info = {
        "name": model_name, 
        "type": model_type, 
        "class": model_instance.__class__.__name__,
        "path": model_path  # <-- Store the path
    }
    logger.info(f"Model successfully attached/reloaded: {model_name} ({model_type}).")


def get_current_model():
    """Returns the globally loaded model *instance*."""
    return custom_model

def get_current_model_info() -> Dict[str, Any]:
    """Returns the dictionary of info about the current model."""
    return current_model_info
    
def initialize_model(model_path_or_dir: str, context_size: int):
    """
    Helper function for model initialization logic (mirrors main.py).
    """
    full_path = os.path.join(settings.MODEL_ROOT_DIR, model_path_or_dir)
    
    # 1. Check if the input is a directory
    if os.path.isdir(full_path):
        # 2. If it's a directory, search for a .gguf file inside it
        gguf_files = [f for f in os.listdir(full_path) if f.lower().endswith('.gguf')]
        
        if gguf_files:
            # GGUF model found (use the first one)
            gguf_filename = gguf_files[0]
            gguf_full_path = os.path.join(full_path, gguf_filename)
            logger.info(f"Initializing GGUF model from: {gguf_full_path}")
            return Llama(model_path=gguf_full_path, n_ctx=context_size, verbose=False)
        else:
            # No GGUF found, assume it's a standard HF/llm model directory
            logger.info(f"Directory check: No GGUF file found. Initializing llm from directory: {full_path}")
            model_dir = full_path

    # 4. Fallback: Assume it's a standard HF model file or directory path for llm
    else:
        logger.info(f"Input treated as standard Hugging Face model path for llm: {full_path}")
        model_dir = full_path

    # If we reach here, we are using llm
    try:
        return LLMCaller(model_name=model_dir)
    except Exception as e:
        raise RuntimeError(f"Failed to load llm model: {e}")