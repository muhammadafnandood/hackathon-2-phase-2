"""Performance optimizations for JWT verification."""

import functools
import time
from typing import Dict, Optional
from ..lib.jwt_constants import EXPIRATION
from jose import jwt
import os


# Simple in-memory cache for decoded JWTs (for performance)
# In production, consider using Redis or similar
_jwt_cache = {}
_CACHE_TTL = 300  # 5 minutes TTL for cached tokens


def _is_token_expired(payload: Dict) -> bool:
    """Check if a token is expired based on its payload."""
    exp_timestamp = payload.get(EXPIRATION)
    if exp_timestamp:
        import datetime
        return datetime.datetime.fromtimestamp(exp_timestamp) < datetime.datetime.utcnow()
    return False


def _get_cache_key(token: str) -> str:
    """Generate a cache key for a token."""
    # Use a hash of the token to avoid storing the full token in cache keys
    import hashlib
    return hashlib.sha256(token.encode()).hexdigest()


def cached_verify_jwt(token: str) -> Optional[Dict[str, str]]:
    """
    Verify JWT with caching for performance optimization.
    
    Args:
        token: JWT token string
        
    Returns:
        Decoded payload dictionary if valid, None otherwise
    """
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise ValueError("Missing BETTER_AUTH_SECRET environment variable")
    
    # Generate cache key
    cache_key = _get_cache_key(token)
    
    # Check if token is in cache
    if cache_key in _jwt_cache:
        cached_item = _jwt_cache[cache_key]
        timestamp, payload = cached_item
        
        # Check if cache entry is still valid (not expired and within TTL)
        if (time.time() - timestamp < _CACHE_TTL) and not _is_token_expired(payload):
            return payload
    
    # Token not in cache or cache expired, decode and verify
    try:
        payload = jwt.decode(token, secret, algorithms=["HS256"])
        
        # Check if token is expired
        if _is_token_expired(payload):
            # Remove from cache if it was there
            if cache_key in _jwt_cache:
                del _jwt_cache[cache_key]
            return None
        
        # Cache the decoded token
        _jwt_cache[cache_key] = (time.time(), payload)
        return payload
    except jwt.JWTError:
        # If decoding fails, remove from cache if it was there
        if cache_key in _jwt_cache:
            del _jwt_cache[cache_key]
        return None


def clear_jwt_cache():
    """Clear the JWT cache."""
    global _jwt_cache
    _jwt_cache = {}


def get_cache_stats():
    """Get statistics about the JWT cache."""
    return {
        "cached_tokens": len(_jwt_cache),
        "ttl_seconds": _CACHE_TTL
    }


# Decorator for functions that need JWT verification with caching
def with_cached_jwt_verification(func):
    """
    Decorator that adds cached JWT verification to a function.
    
    The decorated function should accept a 'token' parameter.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Try to get token from kwargs or args
        token = kwargs.get('token')
        if token is None:
            # Look for token in args
            for arg in args:
                if isinstance(arg, str) and '.' in arg and len(arg.split('.')) == 3:
                    token = arg
                    break
        
        if token is None:
            raise ValueError("Token not found in arguments")
        
        # Verify token with caching
        payload = cached_verify_jwt(token)
        if payload is None:
            raise ValueError("Invalid or expired token")
        
        # Add payload to kwargs for the wrapped function
        kwargs['payload'] = payload
        
        return func(*args, **kwargs)
    return wrapper