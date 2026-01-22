"""Agent for handling ticket management."""

from typing import Dict, List, Optional
from datetime import datetime
import uuid

from agents.base_agent import BaseAgent
from adapters.interfaces import ITicketSystem
from rag.knowledge_base import IAMKnowledgeBase
from models.iam_models import Ticket, TicketStatus, TicketType


class TicketingAgent(BaseAgent):
    """Handles ticket creation and management."""

    def __init__(
        self,
        ticket_store: ITicketSystem,
        knowledge_base: IAMKnowledgeBase,
        llm_model: str = "llama3.1"
    ):
        self.ticket_store = ticket_store
        super().__init__(
            name="TicketingAgent",
            description="Manages access request tickets",
            llm_model=llm_model,
            knowledge_base=knowledge_base
        )

    def _register_tools(self) -> List[Dict]:
        return [
            {
                "name": "create_ticket",
                "description": "Create a new access request ticket",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "title": {"type": "string"},
                        "description": {"type": "string"},
                        "requestor_id": {"type": "string"},
                        "target_user_id": {"type": "string"},
                        "entitlement_ids": {"type": "array", "items": {"type": "string"}},
                        "justification": {"type": "string"}
                    },
                    "required": ["title", "requestor_id", "target_user_id", "entitlement_ids"]
                }
            },
            {
                "name": "update_ticket",
                "description": "Update ticket status or details",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "ticket_id": {"type": "string"},
                        "updates": {"type": "object"}
                    },
                    "required": ["ticket_id", "updates"]
                }
            },
            {
                "name": "search_tickets",
                "description": "Search for tickets",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {"type": "object"}
                    },
                    "required": ["query"]
                }
            }
        ]

    def _get_system_prompt(self) -> str:
        return """You are a ticket management specialist.

Your responsibilities:
1. Create access request tickets
2. Route tickets to appropriate approvers
3. Track ticket status and SLAs
4. Manage approval workflows
5. Document ticket decisions

Always:
- Include clear justification in tickets
- Set appropriate priority based on risk
- Assign to correct approvers
- Track compliance requirements"""

    def create_access_ticket(
        self,
        requestor_id: str,
        target_user_id: str,
        entitlement_ids: List[str],
        justification: str,
        ticket_type: TicketType = TicketType.ACCESS_REQUEST
    ) -> Ticket:
        """Create an access request ticket."""
        ticket_id = f"IAM-{datetime.now().year}-{str(uuid.uuid4())[:6].upper()}"

        ticket = Ticket(
            id=ticket_id,
            type=ticket_type,
            status=TicketStatus.PENDING_APPROVAL,
            title=f"Access Request for {target_user_id}",
            description=f"Requesting access to {len(entitlement_ids)} entitlements",
            requestor_id=requestor_id,
            target_user_id=target_user_id,
            entitlement_ids=entitlement_ids,
            justification=justification,
            created_at=datetime.now().isoformat(),
            updated_at=datetime.now().isoformat(),
            comments=[]
        )

        # Create ticket in store
        created_ticket = self.ticket_store.create_ticket(ticket)

        return created_ticket

    def auto_approve_low_risk(
        self,
        ticket_id: str,
        risk_assessment: Dict
    ) -> Optional[Ticket]:
        """Auto-approve low-risk tickets based on policies."""
        ticket = self.ticket_store.get_ticket(ticket_id)
        if not ticket:
            return None

        # Check if eligible for auto-approval
        if risk_assessment.get("risk_level") == "low" and \
           risk_assessment.get("policy_compliant", False):
            # Auto-approve
            approved_ticket = self.ticket_store.approve_ticket(
                ticket_id,
                approver_id="system_auto",
                comments="Auto-approved: Low risk, policy compliant"
            )
            return approved_ticket

        return None

    def get_pending_tickets(self, approver_id: str = None) -> List[Ticket]:
        """Get pending tickets."""
        if approver_id:
            return self.ticket_store.get_pending_approvals(approver_id)
        else:
            return self.ticket_store.search_tickets({
                "status": TicketStatus.PENDING_APPROVAL.value
            })

    def process_ticket_decision(
        self,
        ticket_id: str,
        decision: str,
        approver_id: str,
        reason: str = None
    ) -> Ticket:
        """Process a ticket approval/denial."""
        if decision.lower() == "approve":
            return self.ticket_store.approve_ticket(
                ticket_id,
                approver_id,
                comments=reason
            )
        else:
            return self.ticket_store.deny_ticket(
                ticket_id,
                approver_id,
                reason=reason or "Request denied"
            )