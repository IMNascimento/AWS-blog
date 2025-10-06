from __future__ import annotations

import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

def getenv_bool(key: str, default: bool = False) -> bool:
    v = os.getenv(key)
    if v is None:
        return default
    return v.lower() in {"1", "true", "t", "yes", "y", "on"}

@dataclass(frozen=True)
class Settings:
    app_name: str = os.getenv("APP_NAME", "BlogCrud")
    app_env: str = os.getenv("APP_ENV", "dev")
    app_debug: bool = getenv_bool("APP_DEBUG", True)
    port: int = int(os.getenv("PORT", "8000"))

    db_host: str = os.getenv("DB_HOST", "localhost")
    db_port: int = int(os.getenv("DB_PORT", "5433"))
    db_name: str = os.getenv("DB_NAME", "blogcrud")
    db_user: str = os.getenv("DB_USER", "blogcrud")
    db_password: str = os.getenv("DB_PASSWORD", "blogcrud")

settings = Settings()
