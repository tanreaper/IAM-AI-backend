"""Pytest fixtures for testing."""

import pytest
from pathlib import Path
import tempfile

from adapters.simulators.sqlite_identity_store import SQLiteIdentityStore
from adapters.simulators.sqlite_ticket_store import SQLiteTicketStore
from adapters.simulators.markdown_doc_store import MarkdownDocStore
from rag.knowledge_base import IAMKnowledgeBase


@pytest.fixture
def temp_db():
    """Create a temporary database for testing."""
    with tempfile.NamedTemporaryFile(suffix=".db") as f:
        yield f.name


@pytest.fixture
def temp_dir():
    """Create a temporary directory for testing."""
    with tempfile.TemporaryDirectory() as d:
        yield Path(d)


@pytest.fixture
def identity_store(temp_db):
    """Create an identity store for testing."""
    return SQLiteIdentityStore(temp_db)


@pytest.fixture
def ticket_store(temp_db):
    """Create a ticket store for testing."""
    return SQLiteTicketStore(temp_db)


@pytest.fixture
def document_store(temp_dir):
    """Create a document store for testing."""
    return MarkdownDocStore(str(temp_dir))


@pytest.fixture
def knowledge_base(temp_dir):
    """Create a knowledge base for testing."""
    return IAMKnowledgeBase(persist_directory=str(temp_dir / "chroma"))