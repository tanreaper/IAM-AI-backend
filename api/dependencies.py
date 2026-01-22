"""Dependency injection for FastAPI."""

from typing import Optional

from adapters.factory import AdapterFactory, AdapterType
from adapters.interfaces import IIdentityStore, ITicketSystem, IDocumentStore
from rag.knowledge_base import IAMKnowledgeBase
from config.settings import Settings

# Singleton instances
_identity_store: Optional[IIdentityStore] = None
_ticket_store: Optional[ITicketSystem] = None
_document_store: Optional[IDocumentStore] = None
_knowledge_base: Optional[IAMKnowledgeBase] = None
_settings: Optional[Settings] = None


def get_settings() -> Settings:
    """Get application settings."""
    global _settings
    if _settings is None:
        _settings = Settings()
    return _settings


def get_identity_store() -> IIdentityStore:
    """Get identity store instance."""
    global _identity_store
    if _identity_store is None:
        settings = get_settings()
        _identity_store = AdapterFactory.get_identity_store(
            AdapterType.SIMULATOR,
            {"db_path": settings.database_path}
        )
    return _identity_store


def get_ticket_store() -> ITicketSystem:
    """Get ticket store instance."""
    global _ticket_store
    if _ticket_store is None:
        settings = get_settings()
        _ticket_store = AdapterFactory.get_ticket_store(
            AdapterType.SIMULATOR,
            {"db_path": settings.database_path}
        )
    return _ticket_store


def get_document_store() -> IDocumentStore:
    """Get document store instance."""
    global _document_store
    if _document_store is None:
        settings = get_settings()
        _document_store = AdapterFactory.get_document_store(
            AdapterType.SIMULATOR,
            {"docs_path": settings.docs_path}
        )
    return _document_store


def get_knowledge_base() -> IAMKnowledgeBase:
    """Get knowledge base instance."""
    global _knowledge_base
    if _knowledge_base is None:
        settings = get_settings()
        _knowledge_base = IAMKnowledgeBase(
            ollama_base_url=settings.ollama_base_url,
            persist_directory=settings.chroma_persist_dir
        )
    return _knowledge_base