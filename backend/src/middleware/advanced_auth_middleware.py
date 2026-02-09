"""Advanced JWT Middleware with enhanced expiration handling."""

from fastapi import HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Dict, Optional
import os
from datetime import datetime
from ..lib.jwt_constants import JWT_ALGORITHM, USER_ID, EMAIL, EXPIRATION
from ..middleware.token_error_handler import handle_expired_token


security = HTTPBearer()


def verify_jwt_with_expiration_check(token: str) -> Optional[Dict[str, str]]:
    """
    Verify JWT token with enhanced expiration checking.
    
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
        
        # Enhanced expiration check
        exp_timestamp = payload.get(EXPIRATION)
        if exp_timestamp:
            # Convert to datetime for comparison
            expiration_time = datetime.utcfromtimestamp(exp_timestamp)
            current_time = datetime.utcnow()
            
            if expiration_time < current_time:
                # Token is expired
                return None
            
            # Check if token is about to expire (within 5 minutes)
            time_until_expiry = expiration_time - current_time
            if time_until_expiry.total_seconds() < 300:  # 5 minutes
                # Could trigger a refresh warning here
                pass
                
        return payload
    except JWTError:
        return None


async def get_current_user_with_expiration_check(
    credentials: HTTPAuthorizationCredentials = Depends(security)
) -> Dict[str, str]:
    """
    Dependency to get current user from JWT with enhanced expiration handling.
    
    Args:
        credentials: HTTP authorization credentials
        
    Returns:
        User data dictionary containing user_id and email
        
    Raises:
        HTTPException: If token is invalid, missing, or expired
    """
    token = credentials.credentials
    user_data = verify_jwt_with_expiration_check(token)
    
    if not user_data:
        # Check if it's an expired token specifically
        try:
            # Try to decode without verification to check expiration
            secret = os.getenv("BETTER_AUTH_SECRET")
            unverified_payload = jwt.get_unverified_claims(token)
            exp_timestamp = unverified_payload.get(EXPIRATION)
            
            if exp_timestamp and datetime.utcfromtimestamp(exp_timestamp) < datetime.utcnow():
                # Token is expired
                raise handle_expired_token()
            else:
                # Token is invalid for other reasons
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid authentication credentials",
                    headers={"WWW-Authenticate": "Bearer"},
                )
        except:
            # Token is malformed or invalid
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid authentication credentials",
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