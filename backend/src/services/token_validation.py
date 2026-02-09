"""Token validation utilities."""

import os
from jose import JWTError, jwt
from typing import Optional, Dict
from ..lib.jwt_constants import JWT_ALGORITHM


def validate_token_signature(token: str) -> bool:
    """
    Validates the signature of a JWT token.
    
    Args:
        token: JWT token string to validate
        
    Returns:
        True if signature is valid, False otherwise
    """
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise ValueError("Missing BETTER_AUTH_SECRET environment variable")
    
    try:
        # Attempt to decode the token with the secret
        jwt.decode(token, secret, algorithms=[JWT_ALGORITHM])
        return True
    except JWTError:
        # If decoding fails, the signature is invalid
        return False


def get_token_payload(token: str) -> Optional[Dict]:
    """
    Gets the payload from a JWT token after validating its signature.
    
    Args:
        token: JWT token string
        
    Returns:
        Token payload as dictionary if valid, None otherwise
    """
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise ValueError("Missing BETTER_AUTH_SECRET environment variable")
    
    try:
        payload = jwt.decode(token, secret, algorithms=[JWT_ALGORITHM])
        return payload
    except JWTError:
        # If decoding fails, return None
        return None