"""User-related request/response schemas."""

from pydantic import BaseModel
from typing import Optional


class UserResponse(BaseModel):
    """User response schema."""
    id: str
    email: str
    name: str
    department: str
    role: str
    status: str
    manager_id: Optional[str] = None
    hire_date: Optional[str] = None
    termination_date: Optional[str] = None
    location: Optional[str] = None
    employee_type: str = "FTE"


class UserCreateRequest(BaseModel):
    """User creation request schema."""
    id: str
    email: str
    name: str
    department: str
    role: str
    status: str
    manager_id: Optional[str] = None
    hire_date: Optional[str] = None
    location: Optional[str] = None
    employee_type: str = "FTE"


class UserUpdateRequest(BaseModel):
    """User update request schema."""
    email: Optional[str] = None
    name: Optional[str] = None
    department: Optional[str] = None
    role: Optional[str] = None
    status: Optional[str] = None
    manager_id: Optional[str] = None
    location: Optional[str] = None
    employee_type: Optional[str] = None