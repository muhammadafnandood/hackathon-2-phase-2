"""Security headers and middleware for protecting against common vulnerabilities."""

from fastapi import FastAPI
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response
from typing import List


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Middleware to add security headers to responses."""
    
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        
        # Set security headers
        response.headers["Strict-Transport-Security"] = "max-age=63072000; includeSubDomains; preload"
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = "geolocation=(), microphone=(), camera=()"
        
        return response


def add_security_headers(app: FastAPI):
    """Add security headers middleware to the FastAPI app."""
    app.add_middleware(SecurityHeadersMiddleware)


# Additional security utilities
def sanitize_input(input_str: str) -> str:
    """Basic input sanitization to prevent injection attacks."""
    if not isinstance(input_str, str):
        return input_str
    
    # Remove potentially dangerous characters
    sanitized = input_str.replace("<", "&lt;").replace(">", "&gt;")
    return sanitized


def validate_jwt_format(token: str) -> bool:
    """Basic validation of JWT format (structure)."""
    if not token or not isinstance(token, str):
        return False
    
    # JWT has 3 parts separated by dots
    parts = token.split('.')
    if len(parts) != 3:
        return False
    
    # Each part should be base64url encoded
    import re
    base64url_pattern = r'^[A-Za-z0-9_-]*$'
    
    for part in parts:
        if not re.match(base64url_pattern, part):
            return False
    
    return True


def is_valid_email_format(email: str) -> bool:
    """Basic validation of email format."""
    import re
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(email_pattern, email))