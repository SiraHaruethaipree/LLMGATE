# secure_config.py

import os
import json
from cryptography.fernet import Fernet
from typing import Dict, List
from src.config.setting_config import settings

# 1. LOAD MASTER KEY
# This is the key that encrypts all other keys. It MUST be set in your environment.
MASTER_KEY = settings.MASTER_ENCRYPTION_KEY

if not MASTER_KEY:
    raise ValueError("MASTER_ENCRYPTION_KEY environment variable not set. Cannot start server.")
    
_fernet = Fernet(MASTER_KEY.encode()) # Initialize the encryption engine

# 2. CONFIG FILE LOCATION
# Ensure this path is on a persistent volume in Docker
CONFIG_FILE_PATH = os.path.join(os.path.dirname(__file__), "secrets.enc.json")

def _load_config() -> Dict[str, Dict[str, str]]:
    """Loads and decrypts the configuration file."""
    if not os.path.exists(CONFIG_FILE_PATH):
        return {} # No config file yet
    
    with open(CONFIG_FILE_PATH, 'r') as f:
        encrypted_config = json.load(f)
    
    # Decrypt the config
    decrypted_config = {}
    for provider, creds in encrypted_config.items():
        decrypted_creds = {}
        for key, enc_value in creds.items():
            try:
                decrypted_creds[key] = _fernet.decrypt(enc_value.encode()).decode()
            except Exception:
                # Handle corrupted data
                decrypted_creds[key] = "DECRYPTION_ERROR"
        decrypted_config[provider] = decrypted_creds
        
    return decrypted_config

def _save_config(config_data: Dict[str, Dict[str, str]]):
    """Encrypts and saves the configuration file."""
    encrypted_config = {}
    for provider, creds in config_data.items():
        encrypted_creds = {}
        for key, value in creds.items():
            encrypted_creds[key] = _fernet.encrypt(value.encode()).decode()
        encrypted_config[provider] = encrypted_creds
    
    with open(CONFIG_FILE_PATH, 'w') as f:
        json.dump(encrypted_config, f, indent=2)

# --- Public Functions ---

def set_provider_config(provider_name: str, credentials: Dict[str, str]):
    """Adds or updates a provider's credentials."""
    config = _load_config() # Load decrypted config
    config[provider_name.lower()] = credentials # Set new data (unencrypted)
    _save_config(config) # Re-encrypt and save everything

def get_provider_config(provider_name: str) -> Dict[str, str]:
    """Securely retrieves decrypted credentials for a specific provider."""
    config = _load_config()
    provider_creds = config.get(provider_name.lower())
    if not provider_creds:
        raise ValueError(f"No credentials found for provider: {provider_name}")
    return provider_creds

def delete_provider_config(provider_name: str):
    """Deletes a provider's credentials."""
    config = _load_config()
    if provider_name.lower() in config:
        del config[provider_name.lower()]
        _save_config(config)
    else:
        raise ValueError(f"No provider found to delete: {provider_name}")

def list_configured_providers() -> List[str]:
    """Returns a list of all configured provider names."""
    config = _load_config()
    return list(config.keys())

def get_provider_info(provider_name: str) -> Dict[str, str]:
    """Gets masked info about a provider (for safe display)."""
    config = _load_config()
    creds = config.get(provider_name.lower())
    if not creds:
        raise ValueError(f"No credentials found for provider: {provider_name}")
    
    # Return keys and masked values (e.g., "api_key": "..._1234")
    masked_creds = {}
    for k, v in creds.items():
        masked_creds[k] = f"..." + v[-4:] if len(v) > 4 else "..."
    return masked_creds