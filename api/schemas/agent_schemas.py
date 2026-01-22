"""Agent-related request/response schemas."""

from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class ChatRequest(BaseModel):
    """Chat request schema."""
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    """Chat response schema."""
    response: str
    conversation_id: str
    sources: List[Dict[str, Any]] = []


class OnboardRequest(BaseModel):
    """Onboarding request schema."""
    name: str
    email: str
    department: str
    role: str
    manager_id: Optional[str] = None
    start_date: Optional[str] = None


class AccessRecommendation(BaseModel):
    """Access recommendation schema."""
    entitlement_id: str
    entitlement_name: str
    risk_level: str
    recommendation: str  # "grant", "deny", "review"
    reason: str


class OnboardResponse(BaseModel):
    """Onboarding response schema."""
    user_id: str
    message: str
    recommended_access: List[AccessRecommendation] = []
    tickets_created: List[str] = []