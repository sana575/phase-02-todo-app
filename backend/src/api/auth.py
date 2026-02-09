"""Authentication API endpoints."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from src.config import get_session
from src.models.user import UserCreate, UserResponse
from src.services import auth_service
from src.middleware.error_handler import create_error_response

router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post("/signup", response_model=dict, status_code=status.HTTP_201_CREATED)
async def signup(
    user_data: UserCreate,
    session: Session = Depends(get_session)
):
    """Create a new user account.

    Returns:
        - token: JWT access token
        - user: User information (without password)
    """
    try:
        user, token = auth_service.signup(session, user_data)

        return {
            "token": token,
            "user": UserResponse(
                id=user.id,
                email=user.email,
                created_at=user.created_at,
                updated_at=user.updated_at
            )
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(e)
        )


@router.post("/signin", response_model=dict)
async def signin(
    user_data: UserCreate,
    session: Session = Depends(get_session)
):
    """Sign in to an existing account.

    Returns:
        - token: JWT access token
        - user: User information (without password)
    """
    try:
        user, token = auth_service.signin(
            session,
            user_data.email,
            user_data.password
        )

        return {
            "token": token,
            "user": UserResponse(
                id=user.id,
                email=user.email,
                created_at=user.created_at,
                updated_at=user.updated_at
            )
        }
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e)
        )


@router.post("/signout", response_model=dict)
async def signout():
    """Sign out from current session.

    Note: With JWT tokens, signout is handled client-side by removing the token.
    This endpoint exists for API consistency and future enhancements.
    """
    return {"message": "Successfully signed out"}
