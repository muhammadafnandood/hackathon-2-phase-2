"""Standardized error messages for authentication failures."""

from enum import Enum


class AuthErrorCode(Enum):
    INVALID_CREDENTIALS = "INVALID_CREDENTIALS"
    ACCOUNT_LOCKED = "ACCOUNT_LOCKED"
    ACCOUNT_DISABLED = "ACCOUNT_DISABLED"
    TOKEN_EXPIRED = "TOKEN_EXPIRED"
    TOKEN_INVALID = "TOKEN_INVALID"
    TOKEN_MALFORMED = "TOKEN_MALFORMED"
    INSUFFICIENT_PERMISSIONS = "INSUFFICIENT_PERMISSIONS"
    USER_NOT_FOUND = "USER_NOT_FOUND"
    SERVER_ERROR = "SERVER_ERROR"
    REQUEST_TOO_FREQUENT = "REQUEST_TOO_FREQUENT"


class AuthErrorMessage:
    """Container for authentication error messages."""
    
    MESSAGES = {
        AuthErrorCode.INVALID_CREDENTIALS: "Invalid email or password.",
        AuthErrorCode.ACCOUNT_LOCKED: "Account is locked due to too many failed attempts.",
        AuthErrorCode.ACCOUNT_DISABLED: "Account has been disabled.",
        AuthErrorCode.TOKEN_EXPIRED: "Authentication token has expired. Please log in again.",
        AuthErrorCode.TOKEN_INVALID: "Invalid authentication token. Please log in again.",
        AuthErrorCode.TOKEN_MALFORMED: "Malformed authentication token.",
        AuthErrorCode.INSUFFICIENT_PERMISSIONS: "Insufficient permissions for this action.",
        AuthErrorCode.USER_NOT_FOUND: "User account not found.",
        AuthErrorCode.SERVER_ERROR: "An error occurred during authentication. Please try again.",
        AuthErrorCode.REQUEST_TOO_FREQUENT: "Too many authentication requests. Please try again later."
    }
    
    @classmethod
    def get_message(cls, error_code: AuthErrorCode) -> str:
        """Get the error message for the given error code."""
        return cls.MESSAGES.get(error_code, "An authentication error occurred.")
    
    @classmethod
    def get_error_response(cls, error_code: AuthErrorCode, additional_info: str = None):
        """Get a standardized error response for the given error code."""
        message = cls.get_message(error_code)
        if additional_info:
            message += f" ({additional_info})"
        
        return {
            "error": error_code.value,
            "message": message
        }


# Convenience functions for common error cases
def invalid_credentials_error(additional_info: str = None):
    return AuthErrorMessage.get_error_response(AuthErrorCode.INVALID_CREDENTIALS, additional_info)


def token_expired_error(additional_info: str = None):
    return AuthErrorMessage.get_error_response(AuthErrorCode.TOKEN_EXPIRED, additional_info)


def token_invalid_error(additional_info: str = None):
    return AuthErrorMessage.get_error_response(AuthErrorCode.TOKEN_INVALID, additional_info)


def insufficient_permissions_error(additional_info: str = None):
    return AuthErrorMessage.get_error_response(AuthErrorCode.INSUFFICIENT_PERMISSIONS, additional_info)


def server_error(additional_info: str = None):
    return AuthErrorMessage.get_error_response(AuthErrorCode.SERVER_ERROR, additional_info)