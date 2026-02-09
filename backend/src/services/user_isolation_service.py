"""Utilities for enforcing user isolation."""

from fastapi import HTTPException
from ..middleware.auth_errors import forbidden_error


def enforce_user_isolation(jwt_user_id: str, request_user_id: str):
    """
    Enforce user isolation by ensuring the JWT user_id matches the request user_id.
    
    Args:
        jwt_user_id: User ID from the JWT token
        request_user_id: User ID from the request path/parameters
        
    Raises:
        HTTPException: If user IDs don't match (403 Forbidden)
    """
    if jwt_user_id != request_user_id:
        raise forbidden_error("Forbidden: User ID mismatch")


def validate_user_access(jwt_user_info: dict, resource_owner_id: str):
    """
    Validate that the authenticated user has access to a specific resource.
    
    Args:
        jwt_user_info: User information extracted from JWT
        resource_owner_id: ID of the resource owner
        
    Raises:
        HTTPException: If the user doesn't have access (403 Forbidden)
    """
    jwt_user_id = jwt_user_info.get("user_id")
    if jwt_user_id != resource_owner_id:
        raise forbidden_error("Forbidden: User does not own this resource")