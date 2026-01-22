"""Ticket-related request/response schemas."""

from pydantic import BaseModel
from typing import Optional, List, Dict


class TicketResponse(BaseModel):
    """Ticket response schema."""
    id: str
    type: str
    status: str
    title: str
    description: str
    requestor_id: str
    target_user_id: str
    entitlement_ids: List[str]
    justification: str
    created_at: str
    updated_at: str
    resolved_at: Optional[str] = None
    assigned_to: Optional[str] = None
    approved_by: Optional[str] = None
    denial_reason: Optional[str] = None
    comments: List[Dict] = []


class TicketCreateRequest(BaseModel):
    """Ticket creation request schema."""
    id: str
    type: str
    status: str
    title: str
    description: str
    requestor_id: str
    target_user_id: str
    entitlement_ids: List[str]
    justification: str
    created_at: str
    updated_at: str
    assigned_to: Optional[str] = None


class TicketUpdateRequest(BaseModel):
    """Ticket update request schema."""
    status: Optional[str] = None
    title: Optional[str] = None
    description: Optional[str] = None
    assigned_to: Optional[str] = None
    justification: Optional[str] = None