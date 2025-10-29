from __future__ import annotations
from typing import Union, Optional

gemini_caller_instance: 'GeminiCaller' | None = None

def set_gemini_caller(caller_instance: 'GeminiCaller'):
    """Sets the global Gemini caller instance."""
    global gemini_caller_instance
    gemini_caller_instance = caller_instance

def get_gemini_caller() -> 'GeminiCaller' | None:
    """Returns the global Gemini caller instance."""
    return gemini_caller_instance