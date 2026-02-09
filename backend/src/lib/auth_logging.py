"""Logging utilities for authentication events."""

import logging
from datetime import datetime
from typing import Dict, Optional
from fastapi import Request
import json


# Set up authentication logger
auth_logger = logging.getLogger("auth")
auth_logger.setLevel(logging.INFO)

# Create a file handler for auth events
file_handler = logging.FileHandler("auth_events.log")
file_handler.setLevel(logging.INFO)

# Create a console handler for auth events
console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

# Create a formatter
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Add handlers to the logger
auth_logger.addHandler(file_handler)
auth_logger.addHandler(console_handler)

# Prevent adding handlers multiple times
auth_logger.propagate = False


def log_successful_login(user_id: str, email: str, ip_address: Optional[str] = None):
    """Log a successful login event."""
    auth_logger.info(
        f"LOGIN_SUCCESS - User ID: {user_id}, Email: {email}, IP: {ip_address}"
    )


def log_failed_login(email: str, reason: str, ip_address: Optional[str] = None):
    """Log a failed login attempt."""
    auth_logger.warning(
        f"LOGIN_FAILED - Email: {email}, Reason: {reason}, IP: {ip_address}"
    )


def log_logout(user_id: str, email: str):
    """Log a logout event."""
    auth_logger.info(
        f"LOGOUT - User ID: {user_id}, Email: {email}"
    )


def log_token_creation(user_id: str, email: str, expiration: datetime):
    """Log a token creation event."""
    auth_logger.info(
        f"TOKEN_CREATED - User ID: {user_id}, Email: {email}, Expires: {expiration}"
    )


def log_token_verification(user_id: str, email: str, status: str):
    """Log a token verification event."""
    auth_logger.info(
        f"TOKEN_VERIFIED - User ID: {user_id}, Email: {email}, Status: {status}"
    )


def log_token_refresh(user_id: str, email: str):
    """Log a token refresh event."""
    auth_logger.info(
        f"TOKEN_REFRESHED - User ID: {user_id}, Email: {email}"
    )


def log_token_expiration(user_id: str, email: str):
    """Log a token expiration event."""
    auth_logger.info(
        f"TOKEN_EXPIRED - User ID: {user_id}, Email: {email}"
    )


def log_unauthorized_access(attempted_endpoint: str, user_id: Optional[str], ip_address: Optional[str]):
    """Log an unauthorized access attempt."""
    auth_logger.warning(
        f"UNAUTHORIZED_ACCESS - Endpoint: {attempted_endpoint}, User ID: {user_id}, IP: {ip_address}"
    )


def log_permission_denied(user_id: str, requested_resource: str, action: str):
    """Log a permission denied event."""
    auth_logger.warning(
        f"PERMISSION_DENIED - User ID: {user_id}, Resource: {requested_resource}, Action: {action}"
    )


def get_client_ip(request: Request) -> Optional[str]:
    """Extract client IP address from request."""
    # Check for forwarded-for header (common with proxies/load balancers)
    forwarded_for = request.headers.get("x-forwarded-for")
    if forwarded_for:
        # Take the first IP if multiple are provided
        return forwarded_for.split(",")[0].strip()
    
    # Check for real-ip header
    real_ip = request.headers.get("x-real-ip")
    if real_ip:
        return real_ip.strip()
    
    # Fall back to client host
    if hasattr(request.client, 'host'):
        return request.client.host
    
    return None