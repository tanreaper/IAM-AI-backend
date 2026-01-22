"""Application configuration settings."""

from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Application
    app_name: str = "Private AI for IAM"
    debug: bool = True

    # Ollama / LLM
    ollama_base_url: str = "http://localhost:11434"
    llm_model: str = "llama3.1"
    embedding_model: str = "nomic-embed-text"

    # Database
    database_path: str = "./data/iam.db"

    # RAG
    chroma_persist_dir: str = "./data/chroma"

    # Document storage
    docs_path: str = "./docs"

    # Adapter types
    identity_store_type: str = "simulator"
    ticket_store_type: str = "simulator"
    document_store_type: str = "simulator"

    # Future: Real integrations
    okta_domain: Optional[str] = None
    okta_api_token: Optional[str] = None
    servicenow_instance: Optional[str] = None
    servicenow_username: Optional[str] = None
    servicenow_password: Optional[str] = None
    confluence_url: Optional[str] = None
    confluence_token: Optional[str] = None

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"