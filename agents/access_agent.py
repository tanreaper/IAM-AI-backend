"""Agent for handling access control and entitlement recommendations."""

from typing import Dict, List, Optional

from agents.base_agent import BaseAgent
from adapters.interfaces import IIdentityStore
from rag.knowledge_base import IAMKnowledgeBase


class AccessAgent(BaseAgent):
    """Handles access recommendations and entitlement management."""

    def __init__(
        self,
        identity_store: IIdentityStore,
        knowledge_base: IAMKnowledgeBase,
        llm_model: str = "llama3.1"
    ):
        self.identity_store = identity_store
        super().__init__(
            name="AccessAgent",
            description="Manages access recommendations and entitlements",
            llm_model=llm_model,
            knowledge_base=knowledge_base
        )

    def _register_tools(self) -> List[Dict]:
        return [
            {
                "name": "get_user_entitlements",
                "description": "Get current entitlements for a user",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string"}
                    },
                    "required": ["user_id"]
                }
            },
            {
                "name": "get_peer_access",
                "description": "Get typical access for peers in same role",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string"}
                    },
                    "required": ["user_id"]
                }
            },
            {
                "name": "check_policy",
                "description": "Check if access violates any policies",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string"},
                        "entitlement_id": {"type": "string"}
                    },
                    "required": ["user_id", "entitlement_id"]
                }
            }
        ]

    def _get_system_prompt(self) -> str:
        return """You are an access control specialist.

Your responsibilities:
1. Recommend appropriate access based on role and department
2. Compare access to peer groups
3. Identify over-provisioned or under-provisioned access
4. Check for separation of duties (SoD) conflicts
5. Ensure compliance with policies

Always:
- Base recommendations on role templates
- Consider risk levels when recommending access
- Flag any policy violations
- Provide justification for recommendations"""

    def review_user_access(self, user_id: str) -> Dict:
        """Review a user's current access."""
        # Get user info
        user = self.identity_store.get_user(user_id)
        if not user:
            return {"error": f"User {user_id} not found"}

        # Get current entitlements
        current_entitlements = self.identity_store.get_user_entitlements(user_id)

        # Get peer access for comparison
        peers = self.identity_store.get_peers(user_id)
        peer_access = []
        for peer in peers[:5]:  # Sample first 5 peers
            peer_access.extend(self.identity_store.get_user_entitlements(peer.id))

        # Get RAG context for role
        role_context = ""
        if self.kb:
            role_context = self.kb.build_context(
                f"Access for {user.role} in {user.department}"
            )

        # Build analysis
        return {
            "user_id": user_id,
            "user_role": user.role,
            "department": user.department,
            "current_access_count": len(current_entitlements),
            "current_access": [e.__dict__ for e in current_entitlements],
            "peer_comparison": {
                "peer_count": len(peers),
                "typical_access_count": len(set(peer_access))
            },
            "recommendations": self._generate_recommendations(
                user, current_entitlements, peer_access, role_context
            )
        }

    def _generate_recommendations(
        self,
        user,
        current_access: List,
        peer_access: List,
        role_context: str
    ) -> Dict:
        """Generate access recommendations."""
        recommendations = {
            "to_add": [],
            "to_remove": [],
            "to_review": []
        }

        # TODO: Implement actual recommendation logic
        # This would analyze:
        # 1. Role template from RAG
        # 2. Peer access patterns
        # 3. Current access vs expected
        # 4. Risk levels
        # 5. Policy compliance

        # For now, return sample recommendations
        if len(current_access) < len(peer_access):
            recommendations["to_review"].append({
                "finding": "User has less access than peers",
                "action": "Review if additional access needed",
                "priority": "medium"
            })

        return recommendations

    def recommend_access(
        self,
        role: str,
        department: str,
        user_type: str = "FTE"
    ) -> Dict:
        """Recommend access for a given role."""
        # Get RAG context
        context = ""
        if self.kb:
            context = self.kb.build_context(
                f"Birthright and requestable access for {role} in {department}"
            )

        # Parse recommendations from context
        # TODO: Implement actual parsing logic

        return {
            "role": role,
            "department": department,
            "birthright_access": [],  # TODO: Parse from context
            "requestable_access": [],  # TODO: Parse from context
            "prohibited_access": [],  # TODO: Parse from context
            "context_used": context[:500] if context else None
        }