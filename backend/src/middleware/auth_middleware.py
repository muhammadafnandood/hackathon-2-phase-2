"""Enhanced JWT Middleware for authentication and authorization."""

from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Dict, Optional
import os
from ..lib.jwt_constants import JWT_ALGORITHM, USER_ID, EMAIL, EXPIRATION
from datetime import datetime


security = HTTPBearer()


def verify_jwt(token: str) -> Optional[Dict[str, str]]:
    """
    Verify JWT token and return decoded payload.
    
    Args:
        token: JWT token string
        
    Returns:
        Decoded payload dictionary if valid, None otherwise
    """
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Server misconfiguration: Missing BETTER_AUTH_SECRET"
        )
    
    try:
        payload = jwt.decode(token, secret, algorithms=[JWT_ALGORITHM])
        
        # Check if token is expired
        exp_timestamp = payload.get(EXPIRATION)
        if exp_timestamp and datetime.fromtimestamp(exp_timestamp) < datetime.utcnow():
            return None
            
        return payload
    except JWTError:
        return None


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> Dict[str, str]:
    """
    Dependency to get current user from JWT.
    
    Args:
        credentials: HTTP authorization credentials
        
    Returns:
        User data dictionary containing user_id and email
        
    Raises:
        HTTPException: If token is invalid, missing, or expired
    """
    token = credentials.credentials
    user_data = verify_jwt(token)
    
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired authentication credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Verify required claims exist
    if not user_data.get(USER_ID) or not user_data.get(EMAIL):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token claims",
            headers={"WWW-Authenticate": "Bearer"},
        )
        
    return user_data


def verify_user_owns_resource(jwt_user_id: str, request_user_id: str) -> bool:
    """
    Verify that the authenticated user owns the resource they're trying to access.
    
    Args:
        jwt_user_id: User ID from the JWT token
        request_user_id: User ID from the request path/params
        
    Returns:
        True if user IDs match, False otherwise
    """
    return jwt_user_id == request_user_id