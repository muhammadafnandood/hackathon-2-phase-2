"""Comprehensive error handling for token-related failures."""

from fastapi import Request, HTTPException, status
from fastapi.responses import JSONResponse
from jose import JWTError
import logging
from ..middleware.auth_errors import unauthorized_error, forbidden_error


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def handle_token_error(request: Request, call_next):
    """
    Middleware to handle token-related errors globally.
    
    Args:
        request: Incoming request
        call_next: Next middleware/function in the chain
        
    Returns:
        Response from the next function or error response
    """
    try:
        response = await call_next(request)
        return response
    except JWTError as e:
        logger.warning(f"JWT Error: {str(e)} for request {request.url}")
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"error": "Invalid JWT token", "detail": str(e)}
        )
    except HTTPException as e:
        # Log the error but re-raise it to maintain FastAPI's error handling
        logger.warning(f"HTTP Error: {e.status_code} - {e.detail} for request {request.url}")
        raise
    except Exception as e:
        # Catch any other unexpected errors
        logger.error(f"Unexpected error: {str(e)} for request {request.url}")
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"error": "Internal server error"}
        )


def log_token_validation_failure(token: str, reason: str):
    """
    Log when a token validation fails.
    
    Args:
        token: The token that failed validation (first few chars only for security)
        reason: Reason for the failure
    """
    # Only log the first few characters of the token for security
    token_preview = token[:10] if token else "None"
    logger.warning(f"Token validation failed for token starting with '{token_preview}': {reason}")


def handle_expired_token():
    """
    Handle the case when a token is expired.
    
    Returns:
        HTTPException with 401 status for expired token
    """
    logger.info("Expired token attempted to access protected resource")
    return unauthorized_error("Token has expired. Please re-authenticate.")