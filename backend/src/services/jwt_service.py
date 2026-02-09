"""Service for JWT token operations."""

from datetime import datetime, timedelta
from typing import Dict, Optional
import os
from jose import jwt
from lib.jwt_constants import (
    JWT_ALGORITHM,
    DEFAULT_JWT_EXPIRATION,
    USER_ID,
    EMAIL,
    EXPIRATION,
    ISSUED_AT
)


def create_access_token(user_id: str, email: str) -> str:
    """
    Create a new access token with user information.
    
    Args:
        user_id: Unique identifier for the user
        email: User's email address
        
    Returns:
        Encoded JWT token string
    """
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise ValueError("Missing BETTER_AUTH_SECRET environment variable")
    
    # Set token expiration
    expire = datetime.utcnow() + timedelta(seconds=DEFAULT_JWT_EXPIRATION)
    
    # Create token payload
    to_encode = {
        USER_ID: user_id,
        EMAIL: email,
        EXPIRATION: expire.timestamp(),
        ISSUED_AT: datetime.utcnow().timestamp()
    }
    
    # Encode the token
    encoded_jwt = jwt.encode(to_encode, secret, algorithm=JWT_ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> Optional[Dict[str, str]]:
    """
    Decode and validate an access token.
    
    Args:
        token: JWT token string
        
    Returns:
        Decoded token payload if valid, None otherwise
    """
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise ValueError("Missing BETTER_AUTH_SECRET environment variable")
    
    try:
        payload = jwt.decode(token, secret, algorithms=[JWT_ALGORITHM])
        
        # Check if token is expired
        exp_timestamp = payload.get(EXPIRATION)
        if exp_timestamp and datetime.fromtimestamp(exp_timestamp) < datetime.utcnow():
            return None
            
        return payload
    except jwt.JWTError:
        return None