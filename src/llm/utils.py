from src.log.logger import logger
import torch
import gc

def clear_memory(model, tokenizer):
    """
    Explicitly deletes model and tokenizer objects and clears the PyTorch memory cache.
    This is critical for sequential benchmarking with limited resources (CPU/VRAM).
    """
    logger.info("-> Clearing model and memory cache...")
    
    # 1. Delete Model and Tokenizer objects
    del model
    del tokenizer
    
    # 2. Collect garbage (Python's memory management)
    gc.collect()
    
    # 3. Clear PyTorch's cache (primarily GPU memory, but good practice even for CPU)
    if torch.cuda.is_available():
        torch.cuda.empty_cache()
    
    # 4. Re-collect garbage to finalize memory release
    gc.collect()
    logger.info("-> Memory cleared.")