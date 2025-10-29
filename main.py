# main.py
from src.llm.llm_api_manager import set_model, initialize_model
from src.llm.llm_cloud_caller import GeminiCaller
from src.llm.llm_api_cloud_manager import set_gemini_caller, get_gemini_caller
from src.config.setting_config import settings
from src.router.gen_route import gen_router
from src.router.llm_route import llm_router
from src.router.chat_route import chat_router
from src.router.prompt_route import prompt_router
from src.router.config_route import config_router
from fastapi.middleware.cors import CORSMiddleware
from src.log.logger import logger
from fastapi import FastAPI
import torch

#AmiGateAI 

# GLOBAL CONFIGURATION
app = FastAPI(title="AmiGateAI Inference API")

origins = [
    # Allow local development frontend (React/Vue/etc.)
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    # Allow all origins for ultimate local flexibility (less secure, but easy for open source)
    "*" 
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"], # Allow all methods (POST, GET, DELETE)
    allow_headers=["*"], # Allow all headers
)

def get_device_type():
    if torch.cuda.is_available():
        return "cuda"
    # Add other checks if necessary (e.g., MPS for M-series Macs)
    return "cpu"

@app.on_event("startup")
async def startup_event():
    """Load the default model once when the FastAPI application starts up."""
    logger.info("Starting up application and loading default model...")
    
    try:
        loaded_model = initialize_model(settings.DEFAULT_MODEL_PATH, settings.CONTEXT_SIZE)
        # Pass the loaded model instance to the router file
        set_model(loaded_model) 
        logger.info("Default model loaded and attached to router.")
    except Exception as e:
        logger.info(f"CRITICAL ERROR: Failed to load default model: {e}")
        
    try:
        gemini_caller = GeminiCaller()
        set_gemini_caller(gemini_caller)
        print("Gemini Caller initialized (API key status TBD by class).")
    except Exception as e:
        print(f"CRITICAL ERROR: Failed to initialize GeminiCaller: {e}")

# Attach all endpoints defined in route.py under the /api prefix (optional prefix)
app.include_router(
    gen_router, 
    prefix="/api",
    tags=["Generation"] # Optional: helps organize docs
)

app.include_router(
    chat_router,
    prefix="/chat",
    tags=["Chat"] # Optional: helps organize docs
)

app.include_router(
    llm_router, 
    prefix="/model",
    tags=["Model Management"] # Optional: helps organize docs
)

app.include_router(
    prompt_router,
    prefix="/prompt",
    tags=["Prompt Management"] # Optional: helps organize docs
)

app.include_router(
    config_router, 
    prefix="/config", 
    tags=["Configuration"])


# Optional: Add a simple root route for health check
@app.get("/")
def read_root():
    return {"status": "Model service is operational", "default_model": settings.DEFAULT_MODEL_PATH}
