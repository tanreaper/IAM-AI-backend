"""Main agent that routes requests to specialized agents."""

from typing import Dict, List, Optional, Tuple

from agents.base_agent import BaseAgent
from agents.lifecycle_agent import LifecycleAgent
from agents.access_agent import AccessAgent
from agents.ticketing_agent import TicketingAgent
from agents.documentation_agent import DocumentationAgent
from adapters.interfaces import IIdentityStore, ITicketSystem, IDocumentStore
from rag.knowledge_base import IAMKnowledgeBase


class OrchestratorAgent(BaseAgent):
    """Main agent that routes requests to specialized agents."""

    def __init__(
        self,
        identity_store: IIdentityStore,
        ticket_store: ITicketSystem,
        document_store: IDocumentStore,
        knowledge_base: IAMKnowledgeBase,
        llm_model: str = "llama3.1"
    ):
        self.identity_store = identity_store
        self.ticket_store = ticket_store
        self.document_store = document_store

        # Initialize sub-agents
        self.lifecycle_agent = LifecycleAgent(identity_store, knowledge_base, llm_model)
        self.access_agent = AccessAgent(identity_store, knowledge_base, llm_model)
        self.ticketing_agent = TicketingAgent(ticket_store, knowledge_base, llm_model)
        self.documentation_agent = DocumentationAgent(document_store, knowledge_base, llm_model)

        # Conversation memory
        self.conversations: Dict[str, List[Dict]] = {}

        super().__init__(
            name="Orchestrator",
            description="Routes IAM requests to specialized agents",
            llm_model=llm_model,
            knowledge_base=knowledge_base
        )

    def _register_tools(self) -> List[Dict]:
        return []  # Orchestrator doesn't have direct tools

    def _get_system_prompt(self) -> str:
        return """You are an IAM (Identity & Access Management) orchestrator.

Your job is to:
1. Understand the user's request
2. Classify the intent (onboarding, access query, access review, ticket management, etc.)
3. Extract relevant entities (user names, roles, departments, entitlements)
4. Route to the appropriate specialist agent
5. Aggregate and present the response

Intent categories:
- ONBOARDING: New employee setup
- OFFBOARDING: Employee leaving
- MOVER: Employee changing roles/departments
- ACCESS_QUERY: Questions about what access someone has or should have
- ACCESS_REQUEST: Requesting new access
- ACCESS_REVIEW: Reviewing/certifying existing access
- TICKET_QUERY: Questions about tickets
- POLICY_QUERY: Questions about IAM policies
- REPORT: Generate reports or documentation

Always be helpful, accurate, and cite sources from the knowledge base."""

    def _classify_intent(self, message: str) -> str:
        """Classify the intent of a message."""
        prompt = f"""Classify this IAM request into one of these categories:
ONBOARDING, OFFBOARDING, MOVER, ACCESS_QUERY, ACCESS_REQUEST,
ACCESS_REVIEW, TICKET_QUERY, POLICY_QUERY, REPORT

Request: {message}

Respond with just the category name."""

        response = self._call_llm([
            {"role": "user", "content": prompt}
        ], use_tools=False)

        return response.strip().upper()

    def _extract_entities(self, message: str) -> Dict:
        """Extract entities from a message."""
        prompt = f"""Extract entities from this IAM request.

Request: {message}

Return a JSON object with these fields (use null if not found):
- user_name: string
- user_email: string
- department: string
- role: string
- manager_name: string
- entitlements: list of strings
- ticket_id: string

JSON:"""

        response = self._call_llm([
            {"role": "user", "content": prompt}
        ], use_tools=False)

        # Parse JSON (with error handling)
        import json
        try:
            return json.loads(response)
        except:
            return {}

    def chat(
        self,
        message: str,
        conversation_id: str = None
    ) -> Tuple[str, List[Dict]]:
        """Process a chat message and return response with sources."""

        # Classify intent
        intent = self._classify_intent(message)

        # Extract entities
        entities = self._extract_entities(message)

        # Route to appropriate agent
        if intent in ["ONBOARDING", "OFFBOARDING", "MOVER"]:
            result = self.lifecycle_agent.process(message, {"entities": entities})
        elif intent in ["ACCESS_QUERY", "ACCESS_REQUEST", "ACCESS_REVIEW"]:
            result = self.access_agent.process(message, {"entities": entities})
        elif intent == "TICKET_QUERY":
            result = self.ticketing_agent.process(message, {"entities": entities})
        elif intent == "POLICY_QUERY":
            result = self.access_agent.process(message, {"entities": entities})
        elif intent == "REPORT":
            result = self.documentation_agent.process(message, {"entities": entities})
        else:
            # Default: use RAG search and general response
            result = self.process(message)

        # Log for audit
        self.documentation_agent.log_interaction(message, result, intent, entities)

        return result["response"], result.get("sources", [])

    def onboard_user(
        self,
        name: str,
        email: str,
        department: str,
        role: str,
        manager_id: str = None
    ) -> Dict:
        """Onboard a new user (programmatic access)."""
        return self.lifecycle_agent.onboard(
            name=name,
            email=email,
            department=department,
            role=role,
            manager_id=manager_id
        )

    def review_access(self, user_id: str) -> Dict:
        """Review a user's access (programmatic access)."""
        return self.access_agent.review_user_access(user_id)

    def offboard_user(self, user_id: str) -> Dict:
        """Offboard a user (programmatic access)."""
        return self.lifecycle_agent.offboard(user_id)