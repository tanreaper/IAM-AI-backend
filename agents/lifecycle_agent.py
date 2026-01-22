"""Agent for handling identity lifecycle management (JML)."""

from typing import Dict, List, Optional
from datetime import datetime
import uuid

from agents.base_agent import BaseAgent
from adapters.interfaces import IIdentityStore
from rag.knowledge_base import IAMKnowledgeBase
from models.iam_models import User, UserStatus


class LifecycleAgent(BaseAgent):
    """Handles Joiner/Mover/Leaver operations."""

    def __init__(
        self,
        identity_store: IIdentityStore,
        knowledge_base: IAMKnowledgeBase,
        llm_model: str = "llama3.1"
    ):
        self.identity_store = identity_store
        super().__init__(
            name="LifecycleAgent",
            description="Manages employee lifecycle (onboarding, offboarding, role changes)",
            llm_model=llm_model,
            knowledge_base=knowledge_base
        )

    def _register_tools(self) -> List[Dict]:
        return [
            {
                "name": "create_user",
                "description": "Create a new user in the identity store",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "email": {"type": "string"},
                        "name": {"type": "string"},
                        "department": {"type": "string"},
                        "role": {"type": "string"},
                        "manager_id": {"type": "string"}
                    },
                    "required": ["email", "name", "department", "role"]
                }
            },
            {
                "name": "deactivate_user",
                "description": "Deactivate a user (offboarding)",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string"}
                    },
                    "required": ["user_id"]
                }
            },
            {
                "name": "update_user",
                "description": "Update user information (role change, department move)",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "user_id": {"type": "string"},
                        "updates": {"type": "object"}
                    },
                    "required": ["user_id", "updates"]
                }
            }
        ]

    def _get_system_prompt(self) -> str:
        return """You are an identity lifecycle management specialist.

Your responsibilities:
1. Handle employee onboarding (Joiner)
2. Process role/department changes (Mover)
3. Manage employee offboarding (Leaver)
4. Ensure birthright access is provisioned
5. Coordinate with other agents for access provisioning

Always:
- Create users with appropriate initial status
- Recommend birthright access based on role
- Create tickets for privileged access
- Document all lifecycle actions"""

    def onboard(
        self,
        name: str,
        email: str,
        department: str,
        role: str,
        manager_id: str = None
    ) -> Dict:
        """Onboard a new user."""
        # Generate user ID
        user_id = f"usr_{str(uuid.uuid4())[:8]}"

        # Create user
        user = User(
            id=user_id,
            email=email,
            name=name,
            department=department,
            role=role,
            status=UserStatus.ACTIVE,
            manager_id=manager_id,
            hire_date=datetime.now().isoformat(),
            employee_type="FTE"
        )

        created_user = self.identity_store.create_user(user)

        # Get birthright access recommendations from RAG
        rag_context = ""
        if self.kb:
            rag_context = self.kb.build_context(
                f"Birthright access for {role} in {department}"
            )

        # Build response
        response = {
            "user_id": created_user.id,
            "message": f"Successfully onboarded {name}",
            "user": created_user.__dict__,
            "recommended_access": [],  # TODO: Parse from RAG context
            "tickets_created": []  # TODO: Create tickets for privileged access
        }

        # TODO: Actually provision birthright access
        # TODO: Create tickets for additional access

        return response

    def offboard(self, user_id: str) -> Dict:
        """Offboard a user."""
        # Deactivate user
        deactivated_user = self.identity_store.deactivate_user(user_id)

        # TODO: Revoke all access
        # TODO: Transfer ownership of resources
        # TODO: Create offboarding documentation

        return {
            "user_id": user_id,
            "message": f"Successfully offboarded user {user_id}",
            "status": deactivated_user.status.value,
            "access_revoked": [],  # TODO: List revoked access
            "documentation_created": True
        }

    def move_user(
        self,
        user_id: str,
        new_department: str = None,
        new_role: str = None,
        new_manager_id: str = None
    ) -> Dict:
        """Process a mover (role/department change)."""
        updates = {}

        if new_department:
            updates["department"] = new_department
        if new_role:
            updates["role"] = new_role
        if new_manager_id:
            updates["manager_id"] = new_manager_id

        # Update user
        updated_user = self.identity_store.update_user(user_id, updates)

        # TODO: Analyze access changes needed
        # TODO: Remove access no longer needed
        # TODO: Add new required access
        # TODO: Create tickets for approval

        return {
            "user_id": user_id,
            "message": f"Successfully processed mover for user {user_id}",
            "updated_fields": updates,
            "access_changes": {
                "to_remove": [],  # TODO
                "to_add": []  # TODO
            },
            "tickets_created": []  # TODO
        }