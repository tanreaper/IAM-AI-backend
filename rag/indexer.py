"""Index documents into the RAG knowledge base."""

from typing import List, Dict
from rag.knowledge_base import IAMKnowledgeBase


class RAGIndexer:
    """Utility class for indexing documents into the knowledge base."""

    def __init__(self, knowledge_base: IAMKnowledgeBase):
        self.kb = knowledge_base

    def index_batch_entitlements(self, entitlements: List[Dict]):
        """Index multiple entitlements."""
        for entitlement in entitlements:
            self.kb.index_entitlement(entitlement)
        print(f"Indexed {len(entitlements)} entitlements")

    def index_batch_decisions(self, decisions: List[Dict]):
        """Index multiple historical decisions."""
        for decision in decisions:
            self.kb.index_decision(decision)
        print(f"Indexed {len(decisions)} decisions")

    def index_batch_roles(self, roles: List[Dict]):
        """Index multiple role templates."""
        for role in roles:
            self.kb.index_role(role)
        print(f"Indexed {len(roles)} roles")

    def index_batch_policies(self, policies: List[Dict]):
        """Index multiple policies."""
        for policy in policies:
            self.kb.index_policy(policy)
        print(f"Indexed {len(policies)} policies")

    def index_from_json_files(self, entitlements_file: str = None,
                            decisions_file: str = None,
                            roles_file: str = None,
                            policies_file: str = None):
        """Index data from JSON files."""
        import json

        if entitlements_file:
            with open(entitlements_file, 'r') as f:
                entitlements = json.load(f)
                self.index_batch_entitlements(entitlements)

        if decisions_file:
            with open(decisions_file, 'r') as f:
                decisions = json.load(f)
                self.index_batch_decisions(decisions)

        if roles_file:
            with open(roles_file, 'r') as f:
                roles = json.load(f)
                self.index_batch_roles(roles)

        if policies_file:
            with open(policies_file, 'r') as f:
                policies = json.load(f)
                self.index_batch_policies(policies)