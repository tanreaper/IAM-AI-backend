"""Search and retrieve context from the knowledge base."""

from typing import List, Dict, Optional
from rag.knowledge_base import IAMKnowledgeBase


class RAGRetriever:
    """Utility class for retrieving context from the knowledge base."""

    def __init__(self, knowledge_base: IAMKnowledgeBase):
        self.kb = knowledge_base

    def get_role_context(self, role_name: str, department: str = None) -> str:
        """Get context about a specific role."""
        query = f"Role: {role_name}"
        if department:
            query += f" Department: {department}"

        return self.kb.build_context(query, top_k=3)

    def get_entitlement_context(self, entitlement_name: str) -> str:
        """Get context about a specific entitlement."""
        query = f"Entitlement: {entitlement_name}"
        return self.kb.build_context(query, top_k=3)

    def get_similar_decisions(self, role: str, entitlement: str,
                            risk_level: str = None) -> List[Dict]:
        """Get similar historical access decisions."""
        query = f"Role: {role} requesting {entitlement}"

        filters = {}
        if risk_level:
            filters["risk_level"] = risk_level

        results = self.kb.search(
            query=query,
            collections=["decisions"],
            top_k=5,
            filters=filters if filters else None
        )

        return results

    def get_policy_context(self, policy_type: str = None) -> str:
        """Get relevant policies."""
        if policy_type:
            query = f"Policy type: {policy_type}"
        else:
            query = "IAM policies and rules"

        return self.kb.build_context(query, top_k=3)

    def get_access_recommendations(self, user_role: str, department: str) -> Dict:
        """Get access recommendations for a user based on role and department."""
        # Get role template
        role_context = self.get_role_context(user_role, department)

        # Get similar decisions
        decisions = self.kb.search(
            query=f"Role: {user_role} Department: {department} approved",
            collections=["decisions"],
            top_k=10,
            filters={"outcome": "approved"}
        )

        # Get relevant policies
        policy_context = self.get_policy_context()

        return {
            "role_context": role_context,
            "similar_decisions": decisions,
            "policy_context": policy_context
        }