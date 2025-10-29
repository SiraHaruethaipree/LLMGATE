from pydantic_settings import BaseSettings

class SettingConfig(BaseSettings):
    MODEL_ROOT_DIR: str 
    DEFAULT_MODEL_PATH: str
    CONTEXT_SIZE: int
    
    MASTER_ENCRYPTION_KEY: str  # For encrypting sensitive data

    class Config:
        env_file = ".env"
        
settings = SettingConfig()