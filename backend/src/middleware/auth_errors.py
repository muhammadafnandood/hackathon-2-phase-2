"""Error handlers for authentication-related errors."""

from fastapi import HTTPException, status
from fastapi.responses import JSONResponse


def unauthorized_error(detail: str = "Not authenticated") -> HTTPException:
    """
    Creates a standardized 401 Unauthorized exception.
    
    Args:
        detail: Error message detail
        
    Returns:
        HTTPException with 401 status code
    """
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def forbidden_error(detail: str = "Access denied") -> HTTPException:
    """
    Creates a standardized 403 Forbidden exception.
    
    Args:
        detail: Error message detail
        
    Returns:
        HTTPException with 403 status code
    """
    return HTTPException(
        status_code=status.HTTP_403_FORBIDDEN,
        detail=detail
    )


def handle_auth_error(error_type: str, detail: str = "") -> JSONResponse:
    """
    Creates appropriate error response based on authentication error type.
    
    Args:
        error_type: Type of authentication error
        detail: Error message detail
        
    Returns:
        JSONResponse with appropriate error details
    """
    if error_type == "unauthorized":
        status_code = status.HTTP_401_UNAUTHORIZED
        if not detail:
            detail = "Unauthorized: Invalid or missing JWT token"
    elif error_type == "forbidden":
        status_code = status.HTTP_403_FORBIDDEN
        if not detail:
            detail = "Forbidden: User ID mismatch"
    else:
        status_code = status.HTTP_400_BAD_REQUEST
        if not detail:
            detail = "Bad Request"
            
    return JSONResponse(
        status_code=status_code,
        content={"error": detail}
    )