"""Data class definitions for IAM entities."""

from dataclasses import dataclass, field
from typing import List, Optional, Dict
from datetime import datetime
from enum import Enum


# ==================== ENUMS ====================

class UserStatus(Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    PENDING = "pending"


class RiskLevel(Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class TicketStatus(Enum):
    DRAFT = "draft"
    PENDING_APPROVAL = "pending_approval"
    APPROVED = "approved"
    DENIED = "denied"
    CANCELLED = "cancelled"
    EXPIRED = "expired"


class TicketType(Enum):
    ACCESS_REQUEST = "access_request"
    ACCESS_REMOVAL = "access_removal"
    ACCESS_REVIEW = "access_review"
    ROLE_CHANGE = "role_change"
    ONBOARDING = "onboarding"
    OFFBOARDING = "offboarding"


# ==================== CORE MODELS ====================

@dataclass
class User:
    """Represents a user/employee in the organization."""
    id: str
    email: str
    name: str
    department: str
    role: str
    status: UserStatus
    manager_id: Optional[str] = None
    hire_date: Optional[str] = None
    termination_date: Optional[str] = None
    location: Optional[str] = None
    employee_type: str = "FTE"  # FTE, Contractor, Vendor


@dataclass
class Entitlement:
    """Represents a permission/access right."""
    id: str
    name: str
    description: str
    system: str
    risk_level: RiskLevel
    owner: str
    typical_roles: List[str] = field(default_factory=list)
    requires_approval: bool = True
    auto_expire_days: Optional[int] = None
    sod_conflicts: List[str] = field(default_factory=list)


@dataclass
class UserEntitlement:
    """Join table: which user has which entitlement."""
    user_id: str
    entitlement_id: str
    granted_at: str
    granted_by: str
    justification: str
    expires_at: Optional[str] = None
    ticket_id: Optional[str] = None


@dataclass
class Ticket:
    """Access request ticket."""
    id: str
    type: TicketType
    status: TicketStatus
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
    comments: List[Dict] = field(default_factory=list)


@dataclass
class AccessDecision:
    """Historical record of access decision for RAG."""
    id: str
    ticket_id: str
    requestor_role: str
    requestor_department: str
    requested_entitlement_id: str
    requested_entitlement_name: str
    outcome: str  # "approved" or "denied"
    reason: str
    decided_by: str
    decided_at: str
    risk_level: RiskLevel
    was_exception: bool = False


@dataclass
class Policy:
    """IAM policy/rule."""
    id: str
    name: str
    description: str
    policy_type: str  # "approval", "sod", "restriction"
    rule: str
    enforcement: str  # "hard_block", "warning", "audit_only"
    affected_roles: List[str] = field(default_factory=list)
    affected_entitlements: List[str] = field(default_factory=list)
    compliance_frameworks: List[str] = field(default_factory=list)
    effective_date: str = ""
    owner: str = ""


@dataclass
class RoleTemplate:
    """Defines access template for a job role."""
    role_name: str
    department: str
    description: str
    birthright_entitlements: List[str] = field(default_factory=list)
    requestable_entitlements: List[str] = field(default_factory=list)
    prohibited_entitlements: List[str] = field(default_factory=list)
    typical_manager_role: str = ""
    career_path: List[str] = field(default_factory=list)