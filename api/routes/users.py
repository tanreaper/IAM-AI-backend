"""User management API endpoints."""

from fastapi import APIRouter, Depends, HTTPException
from typing import List, Optional

from api.dependencies import get_identity_store
from api.schemas.user_schemas import UserResponse, UserCreateRequest, UserUpdateRequest
from models.iam_models import User

router = APIRouter()


@router.get("/", response_model=List[UserResponse])
async def list_users(
    department: Optional[str] = None,
    role: Optional[str] = None,
    status: Optional[str] = None,
    identity_store=Depends(get_identity_store)
) -> List[UserResponse]:
    """List all users with optional filters."""
    try:
        query = {}
        if department:
            query["department"] = department
        if role:
            query["role"] = role
        if status:
            query["status"] = status

        users = identity_store.search_users(query)
        return [UserResponse(**user.__dict__) for user in users]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/", response_model=UserResponse)
async def create_user(
    request: UserCreateRequest,
    identity_store=Depends(get_identity_store)
) -> UserResponse:
    """Create a new user."""
    try:
        user = User(**request.dict())
        created_user = identity_store.create_user(user)
        return UserResponse(**created_user.__dict__)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(
    user_id: str,
    identity_store=Depends(get_identity_store)
) -> UserResponse:
    """Get user details by ID."""
    try:
        user = identity_store.get_user(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        return UserResponse(**user.__dict__)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.patch("/{user_id}", response_model=UserResponse)
async def update_user(
    user_id: str,
    request: UserUpdateRequest,
    identity_store=Depends(get_identity_store)
) -> UserResponse:
    """Update user fields."""
    try:
        updates = request.dict(exclude_unset=True)
        updated_user = identity_store.update_user(user_id, updates)
        return UserResponse(**updated_user.__dict__)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{user_id}/entitlements")
async def get_user_entitlements(
    user_id: str,
    identity_store=Depends(get_identity_store)
):
    """Get all entitlements for a user."""
    try:
        entitlements = identity_store.get_user_entitlements(user_id)
        return [ent.__dict__ for ent in entitlements]
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))