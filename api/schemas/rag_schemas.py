"""RAG-related request/response schemas."""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class RAGSearchRequest(BaseModel):
    """RAG search request schema."""
    query: str
    collections: Optional[List[str]] = None
    top_k: int = 5
    filters: Optional[Dict[str, Any]] = None


class RAGIndexRequest(BaseModel):
    """RAG indexing request schema."""
    document_type: str  # "entitlement", "decision", "role", "policy"
    document: Dict[str, Any]