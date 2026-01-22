"""Tests for data models."""

import pytest
from models.iam_models import (
    User, UserStatus, Entitlement, RiskLevel,
    Ticket, TicketStatus, TicketType
)


def test_user_creation():
    """Test creating a user."""
    user = User(
        id="usr_test",
        email="test@example.com",
        name="Test User",
        department="Engineering",
        role="Software Engineer",
        status=UserStatus.ACTIVE
    )

    assert user.id == "usr_test"
    assert user.email == "test@example.com"
    assert user.status == UserStatus.ACTIVE
    assert user.employee_type == "FTE"  # Default value


def test_entitlement_creation():
    """Test creating an entitlement."""
    entitlement = Entitlement(
        id="ENT-001",
        name="GitHub Access",
        description="Access to GitHub repos",
        system="GitHub",
        risk_level=RiskLevel.MEDIUM,
        owner="Engineering Manager"
    )

    assert entitlement.id == "ENT-001"
    assert entitlement.risk_level == RiskLevel.MEDIUM
    assert entitlement.requires_approval is True  # Default


def test_ticket_creation():
    """Test creating a ticket."""
    ticket = Ticket(
        id="IAM-2024-001",
        type=TicketType.ACCESS_REQUEST,
        status=TicketStatus.PENDING_APPROVAL,
        title="Access Request",
        description="Requesting access",
        requestor_id="usr_001",
        target_user_id="usr_001",
        entitlement_ids=["ENT-001"],
        justification="Need for project",
        created_at="2024-01-01T00:00:00",
        updated_at="2024-01-01T00:00:00"
    )

    assert ticket.id == "IAM-2024-001"
    assert ticket.type == TicketType.ACCESS_REQUEST
    assert ticket.status == TicketStatus.PENDING_APPROVAL
    assert len(ticket.entitlement_ids) == 1