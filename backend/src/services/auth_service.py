"""Authentication service for user signup, signin, and signout."""
from sqlmodel import Session, select
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
from typing import Optional
from uuid import UUID

from src.models.user import User, UserCreate, UserResponse
from src.config import settings

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# JWT settings
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 24 hours


def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash."""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(user_id: UUID, email: str) -> str:
    """Create a JWT access token."""
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode = {
        "sub": str(user_id),
        "email": email,
        "exp": expire
    }
    encoded_jwt = jwt.encode(to_encode, settings.AUTH_SECRET, algorithm=ALGORITHM)
    return encoded_jwt


def signup(session: Session, user_data: UserCreate) -> tuple[User, str]:
    """Create a new user account.

    Returns:
        Tuple of (User, access_token)

    Raises:
        ValueError: If email already exists
    """
    # Check if email already exists
    existing_user = session.exec(
        select(User).where(User.email == user_data.email.lower())
    ).first()

    if existing_user:
        raise ValueError("Email already registered")

    # Create new user
    hashed_password = hash_password(user_data.password)
    user = User(
        email=user_data.email.lower(),
        password_hash=hashed_password
    )

    session.add(user)
    session.commit()
    session.refresh(user)

    # Create access token
    token = create_access_token(user.id, user.email)

    return user, token


def signin(session: Session, email: str, password: str) -> tuple[User, str]:
    """Authenticate a user and create a session.

    Returns:
        Tuple of (User, access_token)

    Raises:
        ValueError: If credentials are invalid
    """
    # Find user by email
    user = session.exec(
        select(User).where(User.email == email.lower())
    ).first()

    if not user:
        raise ValueError("Invalid email or password")

    # Verify password
    if not verify_password(password, user.password_hash):
        raise ValueError("Invalid email or password")

    # Create access token
    token = create_access_token(user.id, user.email)

    return user, token


def get_user_by_id(session: Session, user_id: UUID) -> Optional[User]:
    """Get a user by their ID."""
    return session.get(User, user_id)
