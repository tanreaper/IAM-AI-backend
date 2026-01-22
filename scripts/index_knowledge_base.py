"""Index data into the RAG knowledge base."""

import json
from pathlib import Path
import sys

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from rag.knowledge_base import IAMKnowledgeBase
from rag.indexer import RAGIndexer


def main():
    """Index all data into ChromaDB."""
    print("Initializing knowledge base...")
    kb = IAMKnowledgeBase()
    indexer = RAGIndexer(kb)

    data_dir = Path("data")

    # Index entitlements
    if (data_dir / "entitlements.json").exists():
        print("Indexing entitlements...")
        with open(data_dir / "entitlements.json", "r") as f:
            entitlements = json.load(f)
        indexer.index_batch_entitlements(entitlements)
    else:
        print("⚠ entitlements.json not found - run seed_data.py first")

    # Index role templates
    if (data_dir / "role_templates.json").exists():
        print("Indexing role templates...")
        with open(data_dir / "role_templates.json", "r") as f:
            roles = json.load(f)
        indexer.index_batch_roles(roles)
    else:
        print("⚠ role_templates.json not found")

    # Index historical decisions
    if (data_dir / "decisions.json").exists():
        print("Indexing historical decisions...")
        with open(data_dir / "decisions.json", "r") as f:
            decisions = json.load(f)
        indexer.index_batch_decisions(decisions)
    else:
        print("⚠ decisions.json not found")

    # Index policies
    if (data_dir / "policies.json").exists():
        print("Indexing policies...")
        with open(data_dir / "policies.json", "r") as f:
            policies = json.load(f)
        indexer.index_batch_policies(policies)
    else:
        print("⚠ policies.json not found")

    print("\n✓ Knowledge base indexing complete!")


if __name__ == "__main__":
    main()