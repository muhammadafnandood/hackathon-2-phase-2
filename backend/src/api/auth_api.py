"""Authentication endpoints implementation."""

from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel
from typing import Optional
from uuid import uuid4
from services.jwt_service import create_access_token
from lib.jwt_constants import DEFAULT_JWT_EXPIRATION
from models.task_models import User, UserRead
from database.session import get_async_session
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlmodel import select
from passlib.context import CryptContext
from middleware.jwt_auth_middleware import get_current_user


# Password hashing context with proper bcrypt backend
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto", bcrypt__ident="2b", bcrypt__rounds=12)

router = APIRouter(prefix="/api/auth")


class LoginRequest(BaseModel):
    email: str
    password: str


class SignupRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    token: str
    user: dict
    expires_in: int


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hashed password."""
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """Generate a hash for the given password."""
    # Ensure password is not longer than 72 bytes for bcrypt
    if len(password.encode('utf-8')) > 72:
        password = password.encode('utf-8')[:72].decode('utf-8', errors='ignore')
    return pwd_context.hash(password)


async def authenticate_user(email: str, password: str, session: AsyncSession) -> Optional[User]:
    """Authenticate a user by email and password."""
    # Find user by email
    statement = select(User).where(User.email == email)
    result = await session.execute(statement)
    user = result.first()

    if user:
        user = user[0]  # Extract user from tuple
        if verify_password(password, user.hashed_password):
            return user
    
    return None


@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest, session: AsyncSession = Depends(get_async_session)):
    """
    Authenticate user and return JWT token.

    Args:
        request: Login credentials (email and password)
        session: Database session

    Returns:
        LoginResponse with JWT token and user info
    """
    user = await authenticate_user(request.email, request.password, session)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    # Create access token
    token = create_access_token(user_id=str(user.id), email=user.email)

    # Prepare response
    response_data = LoginResponse(
        token=token,
        user={
            "user_id": str(user.id),
            "email": user.email
        },
        expires_in=DEFAULT_JWT_EXPIRATION
    )

    return response_data


@router.post("/signup", response_model=UserRead)
async def signup(request: SignupRequest, session: AsyncSession = Depends(get_async_session)):
    """
    Create a new user account.

    Args:
        request: Signup credentials (email and password)
        session: Database session

    Returns:
        Created user information
    """
    # Check if user already exists
    statement = select(User).where(User.email == request.email)
    result = await session.execute(statement)
    existing_user = result.first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create new user
    hashed_password = get_password_hash(request.password)
    user = User(
        email=request.email,
        hashed_password=hashed_password
    )
    
    session.add(user)
    await session.commit()
    await session.refresh(user)
    
    return user


@router.get("/verify")
async def verify_token(current_user: dict = Depends(get_current_user)):
    """
    Verify if the provided token is valid.

    Args:
        current_user: The authenticated user (from JWT)

    Returns:
        User information if token is valid
    """
    return {"valid": True, "user": current_user}