"""Markdown-based document store simulator."""

import os
import json
import hashlib
from typing import List, Optional, Dict
from datetime import datetime
from pathlib import Path

from adapters.interfaces import IDocumentStore


class MarkdownDocStore(IDocumentStore):
    """Markdown file implementation of document store for development."""

    def __init__(self, docs_path: str):
        self.docs_path = Path(docs_path)
        self.docs_path.mkdir(parents=True, exist_ok=True)
        self.index_file = self.docs_path / ".index.json"
        self._load_index()

    def _load_index(self):
        """Load document index."""
        if self.index_file.exists():
            with open(self.index_file, 'r') as f:
                self.index = json.load(f)
        else:
            self.index = {}
            self._save_index()

    def _save_index(self):
        """Save document index."""
        with open(self.index_file, 'w') as f:
            json.dump(self.index, f, indent=2)

    def _generate_id(self, title: str) -> str:
        """Generate a unique document ID."""
        timestamp = datetime.now().isoformat()
        content = f"{title}_{timestamp}"
        return hashlib.md5(content.encode()).hexdigest()[:12]

    def create_document(self, title: str, content: str,
                        metadata: Dict = None) -> Dict:
        """Create a new document."""
        doc_id = self._generate_id(title)
        filename = f"{doc_id}.md"
        filepath = self.docs_path / filename

        # Create markdown content with metadata
        doc_content = f"""---
id: {doc_id}
title: {title}
created_at: {datetime.now().isoformat()}
updated_at: {datetime.now().isoformat()}
"""
        if metadata:
            for key, value in metadata.items():
                doc_content += f"{key}: {value}\n"
        doc_content += "---\n\n"
        doc_content += content

        # Write file
        with open(filepath, 'w') as f:
            f.write(doc_content)

        # Update index
        self.index[doc_id] = {
            "id": doc_id,
            "title": title,
            "filename": filename,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "metadata": metadata or {}
        }
        self._save_index()

        return self.index[doc_id]

    def get_document(self, doc_id: str) -> Optional[Dict]:
        """Get document by ID."""
        if doc_id not in self.index:
            return None

        doc_info = self.index[doc_id]
        filepath = self.docs_path / doc_info["filename"]

        if not filepath.exists():
            return None

        with open(filepath, 'r') as f:
            content = f.read()

        return {
            **doc_info,
            "content": content
        }

    def update_document(self, doc_id: str, content: str,
                        metadata: Dict = None) -> Dict:
        """Update document content."""
        if doc_id not in self.index:
            raise ValueError(f"Document {doc_id} not found")

        doc_info = self.index[doc_id]
        filepath = self.docs_path / doc_info["filename"]

        # Update markdown content
        doc_content = f"""---
id: {doc_id}
title: {doc_info['title']}
created_at: {doc_info['created_at']}
updated_at: {datetime.now().isoformat()}
"""
        if metadata:
            for key, value in metadata.items():
                doc_content += f"{key}: {value}\n"
        doc_content += "---\n\n"
        doc_content += content

        # Write file
        with open(filepath, 'w') as f:
            f.write(doc_content)

        # Update index
        self.index[doc_id]["updated_at"] = datetime.now().isoformat()
        if metadata:
            self.index[doc_id]["metadata"] = metadata
        self._save_index()

        return self.index[doc_id]

    def delete_document(self, doc_id: str) -> bool:
        """Delete a document."""
        if doc_id not in self.index:
            return False

        doc_info = self.index[doc_id]
        filepath = self.docs_path / doc_info["filename"]

        # Delete file
        if filepath.exists():
            os.remove(filepath)

        # Remove from index
        del self.index[doc_id]
        self._save_index()

        return True

    def search_documents(self, query: str) -> List[Dict]:
        """Search documents by text."""
        results = []
        query_lower = query.lower()

        for doc_id, doc_info in self.index.items():
            filepath = self.docs_path / doc_info["filename"]

            if filepath.exists():
                with open(filepath, 'r') as f:
                    content = f.read().lower()

                # Search in title and content
                if query_lower in doc_info["title"].lower() or query_lower in content:
                    results.append({
                        **doc_info,
                        "content_snippet": content[:200]  # First 200 chars
                    })

        return results

    def list_documents(self, parent_id: str = None) -> List[Dict]:
        """List all documents."""
        # Simple implementation - no hierarchy support yet
        return list(self.index.values())