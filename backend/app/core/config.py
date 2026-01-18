import json
import os
from pydantic import BaseModel
from passlib.context import CryptContext

# Setup password hashing context for default generation
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

CONFIG_FILE = "config.json"

class Settings(BaseModel):
    salon_name: str
    server_port: int
    tablet_pin: str
    developer_password_hash: str

def load_config() -> Settings:
    """
    Loads config from config.json.
    If file is missing, creates it with default values.
    """
    if not os.path.exists(CONFIG_FILE):
        # Generate a default config
        print(f"[{CONFIG_FILE}] not found. Creating default configuration...")
        
        # Default password is "admin"
        default_hash = pwd_context.hash("admin")
        
        default_settings = {
            "salon_name": "TS Saloon Default",
            "server_port": 8000,
            "tablet_pin": "1234",
            "developer_password_hash": default_hash
        }
        
        with open(CONFIG_FILE, "w") as f:
            json.dump(default_settings, f, indent=4)
            
        return Settings(**default_settings)

    try:
        with open(CONFIG_FILE, "r") as f:
            data = json.load(f)
            return Settings(**data)
    except (json.JSONDecodeError, ValueError) as e:
        print(f"CRITICAL ERROR: {CONFIG_FILE} is corrupt. {e}")
        raise

# Global settings instance
settings = load_config()