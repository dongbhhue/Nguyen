"""
Configuration settings for the English Learning App backend
"""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""

    # LLM Configuration (Ollama)
    ollama_base_url: str = "http://localhost:11434/v1"
    llm_model: str = "llama3"  # Default to llama3, user can change via env
    
    # Audio Configuration
    tts_provider: str = "gtts"  # google_tts
    stt_provider: str = "google" # google_speech_recognition

    # Server Configuration
    backend_host: str = "0.0.0.0"
    backend_port: int = 8000
    frontend_url: str = "http://localhost:5173"

    # Environment
    env: str = "development"

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
