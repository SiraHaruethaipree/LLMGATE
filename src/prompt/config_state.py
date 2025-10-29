from src.prompt.default_prompt import DEFAULT_SYSTEM_PROMPT
from src.log.logger import logger

current_system_prompt: str = DEFAULT_SYSTEM_PROMPT

def get_current_system_prompt() -> str:
    """Returns the current system prompt."""
    return current_system_prompt

def set_current_system_prompt(new_prompt: str):
    """Sets a new system prompt."""
    global current_system_prompt
    current_system_prompt = new_prompt
    logger.info(f"System prompt updated. Length: {len(new_prompt)}")