"""Utility functions for extracting user identity from JWT."""

from typing import Dict, Optional
from src.lib.jwt_constants import USER_ID, EMAIL
from src.middleware.jwt_auth_middleware import verify_jwt


def extract_user_identity_from_token(token: str) -> Optional[Dict[str, str]]:
    """
    Extract user identity (user_id and email) from JWT token.
    
    Args:
        token: JWT token string
        
    Returns:
        Dictionary with user_id and email if extraction successful, None otherwise
    """
    payload = verify_jwt(token)
    
    if not payload:
        return None
    
    user_id = payload.get(USER_ID)
    email = payload.get(EMAIL)
    
    if not user_id or not email:
        return None
    
    return {
        "user_id": user_id,
        "email": email
    }


def get_user_id_from_token(token: str) -> Optional[str]:
    """
    Extract only the user_id from JWT token.
    
    Args:
        token: JWT token string
        
    Returns:
        User ID string if extraction successful, None otherwise
    """
    identity = extract_user_identity_from_token(token)
    return identity.get(USER_ID) if identity else None


def get_email_from_token(token: str) -> Optional[str]:
    """
    Extract only the email from JWT token.
    
    Args:
        token: JWT token string
        
    Returns:
        Email string if extraction successful, None otherwise
    """
    identity = extract_user_identity_from_token(token)
    return identity.get(EMAIL) if identity else None