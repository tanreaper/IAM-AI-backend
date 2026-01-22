"""Agent-related API endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any

from api.dependencies import (
    get_identity_store,
    get_ticket_store,
    get_document_store,
    get_knowledge_base
)
from api.schemas.agent_schemas import (
    ChatRequest,
    ChatResponse,
    OnboardRequest,
    OnboardResponse
)
from agents.orchestrator import OrchestratorAgent

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    identity_store=Depends(get_identity_store),
    ticket_store=Depends(get_ticket_store),
    document_store=Depends(get_document_store),
    knowledge_base=Depends(get_knowledge_base)
) -> ChatResponse:
    """Chat with the AI agent."""
    try:
        orchestrator = OrchestratorAgent(
            identity_store=identity_store,
            ticket_store=ticket_store,
            document_store=document_store,
            knowledge_base=knowledge_base
        )

        response, sources = orchestrator.chat(
            message=request.message,
            conversation_id=request.conversation_id
        )

        return ChatResponse(
            response=response,
            conversation_id=request.conversation_id or "default",
            sources=sources
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/onboard", response_model=OnboardResponse)
async def onboard_user(
    request: OnboardRequest,
    identity_store=Depends(get_identity_store),
    ticket_store=Depends(get_ticket_store),
    document_store=Depends(get_document_store),
    knowledge_base=Depends(get_knowledge_base)
) -> OnboardResponse:
    """Onboard a new user."""
    try:
        orchestrator = OrchestratorAgent(
            identity_store=identity_store,
            ticket_store=ticket_store,
            document_store=document_store,
            knowledge_base=knowledge_base
        )

        result = orchestrator.onboard_user(
            name=request.name,
            email=request.email,
            department=request.department,
            role=request.role,
            manager_id=request.manager_id
        )

        return OnboardResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/access-review/{user_id}")
async def review_user_access(
    user_id: str,
    identity_store=Depends(get_identity_store),
    ticket_store=Depends(get_ticket_store),
    document_store=Depends(get_document_store),
    knowledge_base=Depends(get_knowledge_base)
) -> Dict[str, Any]:
    """Review a user's access."""
    try:
        orchestrator = OrchestratorAgent(
            identity_store=identity_store,
            ticket_store=ticket_store,
            document_store=document_store,
            knowledge_base=knowledge_base
        )

        return orchestrator.review_access(user_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/offboard/{user_id}")
async def offboard_user(
    user_id: str,
    identity_store=Depends(get_identity_store),
    ticket_store=Depends(get_ticket_store),
    document_store=Depends(get_document_store),
    knowledge_base=Depends(get_knowledge_base)
) -> Dict[str, Any]:
    """Offboard a user."""
    try:
        orchestrator = OrchestratorAgent(
            identity_store=identity_store,
            ticket_store=ticket_store,
            document_store=document_store,
            knowledge_base=knowledge_base
        )

        return orchestrator.offboard_user(user_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))