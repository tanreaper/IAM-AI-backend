"""Interface definitions for adapters."""

from abc import ABC, abstractmethod
from typing import List, Optional, Dict
from models.iam_models import User, Entitlement, Ticket, UserEntitlement


class IIdentityStore(ABC):
    """Interface for identity providers (Okta, Azure AD, etc.)."""

    @abstractmethod
    def get_user(self, user_id: str) -> Optional[User]:
        """Get user by ID."""
        pass

    @abstractmethod
    def get_user_by_email(self, email: str) -> Optional[User]:
        """Get user by email."""
        pass

    @abstractmethod
    def create_user(self, user: User) -> User:
        """Create a new user."""
        pass

    @abstractmethod
    def update_user(self, user_id: str, updates: Dict) -> User:
        """Update user fields."""
        pass

    @abstractmethod
    def deactivate_user(self, user_id: str) -> User:
        """Deactivate (offboard) a user."""
        pass

    @abstractmethod
    def search_users(self, query: Dict) -> List[User]:
        """Search users by criteria."""
        pass

    @abstractmethod
    def get_user_entitlements(self, user_id: str) -> List[Entitlement]:
        """Get all entitlements for a user."""
        pass

    @abstractmethod
    def get_peers(self, user_id: str) -> List[User]:
        """Get users in same department and role."""
        pass

    @abstractmethod
    def assign_entitlement(self, user_id: str, entitlement_id: str,
                          granted_by: str, justification: str) -> UserEntitlement:
        """Assign an entitlement to a user."""
        pass

    @abstractmethod
    def revoke_entitlement(self, user_id: str, entitlement_id: str) -> bool:
        """Revoke an entitlement from a user."""
        pass


class ITicketSystem(ABC):
    """Interface for ticketing systems (ServiceNow, Jira, etc.)."""

    @abstractmethod
    def create_ticket(self, ticket: Ticket) -> Ticket:
        """Create a new ticket."""
        pass

    @abstractmethod
    def get_ticket(self, ticket_id: str) -> Optional[Ticket]:
        """Get ticket by ID."""
        pass

    @abstractmethod
    def update_ticket(self, ticket_id: str, updates: Dict, updated_by: str) -> Ticket:
        """Update ticket fields."""
        pass

    @abstractmethod
    def search_tickets(self, query: Dict) -> List[Ticket]:
        """Search tickets by criteria."""
        pass

    @abstractmethod
    def get_pending_approvals(self, approver_id: str) -> List[Ticket]:
        """Get tickets pending approval by a user."""
        pass

    @abstractmethod
    def approve_ticket(self, ticket_id: str, approver_id: str,
                       comments: str = None) -> Ticket:
        """Approve a ticket."""
        pass

    @abstractmethod
    def deny_ticket(self, ticket_id: str, approver_id: str, reason: str) -> Ticket:
        """Deny a ticket."""
        pass

    @abstractmethod
    def add_comment(self, ticket_id: str, author_id: str, comment: str) -> Dict:
        """Add comment to ticket."""
        pass

    @abstractmethod
    def get_ticket_history(self, ticket_id: str) -> List[Dict]:
        """Get audit trail for ticket."""
        pass


class IDocumentStore(ABC):
    """Interface for documentation systems (Confluence, Notion, etc.)."""

    @abstractmethod
    def create_document(self, title: str, content: str,
                        metadata: Dict = None) -> Dict:
        """Create a new document."""
        pass

    @abstractmethod
    def get_document(self, doc_id: str) -> Optional[Dict]:
        """Get document by ID."""
        pass

    @abstractmethod
    def update_document(self, doc_id: str, content: str,
                        metadata: Dict = None) -> Dict:
        """Update document content."""
        pass

    @abstractmethod
    def delete_document(self, doc_id: str) -> bool:
        """Delete a document."""
        pass

    @abstractmethod
    def search_documents(self, query: str) -> List[Dict]:
        """Search documents by text."""
        pass

    @abstractmethod
    def list_documents(self, parent_id: str = None) -> List[Dict]:
        """List all documents."""
        pass