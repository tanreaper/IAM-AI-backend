"""Ticket management API endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional, Dict

from api.dependencies import get_ticket_store
from api.schemas.ticket_schemas import TicketResponse, TicketCreateRequest, TicketUpdateRequest
from models.iam_models import Ticket

router = APIRouter()


@router.get("/", response_model=List[TicketResponse])
async def list_tickets(
    status: Optional[str] = None,
    requestor_id: Optional[str] = None,
    ticket_store=Depends(get_ticket_store)
) -> List[TicketResponse]:
    """List all tickets with optional filters."""
    try:
        query = {}
        if status:
            query["status"] = status
        if requestor_id:
            query["requestor_id"] = requestor_id

        tickets = ticket_store.search_tickets(query)
        return [TicketResponse(**ticket.__dict__) for ticket in tickets]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=TicketResponse)
async def create_ticket(
    request: TicketCreateRequest,
    ticket_store=Depends(get_ticket_store)
) -> TicketResponse:
    """Create a new ticket."""
    try:
        ticket = Ticket(**request.dict())
        created_ticket = ticket_store.create_ticket(ticket)
        return TicketResponse(**created_ticket.__dict__)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{ticket_id}", response_model=TicketResponse)
async def get_ticket(
    ticket_id: str,
    ticket_store=Depends(get_ticket_store)
) -> TicketResponse:
    """Get ticket details by ID."""
    try:
        ticket = ticket_store.get_ticket(ticket_id)
        if not ticket:
            raise HTTPException(status_code=404, detail="Ticket not found")
        return TicketResponse(**ticket.__dict__)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{ticket_id}", response_model=TicketResponse)
async def update_ticket(
    ticket_id: str,
    request: TicketUpdateRequest,
    ticket_store=Depends(get_ticket_store)
) -> TicketResponse:
    """Update ticket fields."""
    try:
        updates = request.dict(exclude_unset=True)
        updated_ticket = ticket_store.update_ticket(
            ticket_id,
            updates,
            updated_by="api_user"  # TODO: Get from auth context
        )
        return TicketResponse(**updated_ticket.__dict__)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{ticket_id}/approve")
async def approve_ticket(
    ticket_id: str,
    comments: Optional[str] = None,
    ticket_store=Depends(get_ticket_store)
) -> Dict:
    """Approve a ticket."""
    try:
        approved_ticket = ticket_store.approve_ticket(
            ticket_id,
            approver_id="api_user",  # TODO: Get from auth context
            comments=comments
        )
        return {"status": "approved", "ticket": approved_ticket.__dict__}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{ticket_id}/deny")
async def deny_ticket(
    ticket_id: str,
    reason: str,
    ticket_store=Depends(get_ticket_store)
) -> Dict:
    """Deny a ticket."""
    try:
        denied_ticket = ticket_store.deny_ticket(
            ticket_id,
            approver_id="api_user",  # TODO: Get from auth context
            reason=reason
        )
        return {"status": "denied", "ticket": denied_ticket.__dict__}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{ticket_id}/history")
async def get_ticket_history(
    ticket_id: str,
    ticket_store=Depends(get_ticket_store)
) -> List[Dict]:
    """Get ticket audit trail."""
    try:
        history = ticket_store.get_ticket_history(ticket_id)
        return history
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))