from typing import Optional, List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "hibiki-geo-politique-backend"
    environment: str = "development"

    # Sécurité
    jwt_secret_key: str = "change-me-in-prod"
    jwt_algorithm: str = "HS256"
    jwt_access_token_expires_minutes: int = 60

    # Hibiki
    hibiki_base_url: Optional[str] = None
    hibiki_api_key: Optional[str] = None
    hibiki_hf_repo: str = "kyutai/hibiki-1b-pytorch-bf16"

    # CORS
    cors_allow_origins: List[str] = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()



