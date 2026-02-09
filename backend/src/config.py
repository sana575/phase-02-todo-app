"""Application configuration and settings."""
import os
from typing import Optional
from pydantic_settings import BaseSettings
from sqlmodel import create_engine, Session


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://user:password@localhost:5432/todo_db"
    )

    # Authentication
    AUTH_SECRET: str = os.getenv("AUTH_SECRET", "")
    AUTH_URL: str = os.getenv("AUTH_URL", "http://localhost:8000")

    # Application
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    CORS_ORIGINS: str = os.getenv("CORS_ORIGINS", "http://localhost:3000")

    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()

# Database engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.ENVIRONMENT == "development",
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10
)


def get_session():
    """Get database session for dependency injection."""
    with Session(engine) as session:
        yield session
