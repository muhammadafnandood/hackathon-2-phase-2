"""Test suite for JWT authentication functionality."""

import pytest
from datetime import datetime, timedelta
import os
from unittest.mock import patch
from jose import jwt

from src.services.jwt_service import create_access_token, decode_access_token
from src.lib.jwt_constants import JWT_ALGORITHM, DEFAULT_JWT_EXPIRATION, USER_ID, EMAIL
from src.services.token_validation import validate_token_signature, get_token_payload
from src.middleware.auth_middleware import verify_jwt


# Set a test secret for testing
TEST_SECRET = "test-secret-for-unit-tests-32-chars"
os.environ["BETTER_AUTH_SECRET"] = TEST_SECRET


def test_create_access_token():
    """Test creating an access token with user information."""
    user_id = "test-user-id"
    email = "test@example.com"
    
    token = create_access_token(user_id, email)
    
    # Verify token was created
    assert token is not None
    assert isinstance(token, str)
    
    # Decode the token to verify contents
    decoded = jwt.decode(token, TEST_SECRET, algorithms=[JWT_ALGORITHM])
    assert decoded[USER_ID] == user_id
    assert decoded[EMAIL] == email
    assert decoded["exp"] is not None
    assert decoded["iat"] is not None


def test_decode_access_token_valid():
    """Test decoding a valid access token."""
    user_id = "test-user-id"
    email = "test@example.com"
    
    # Create a token
    token = create_access_token(user_id, email)
    
    # Decode the token
    payload = decode_access_token(token)
    
    # Verify the payload
    assert payload is not None
    assert payload[USER_ID] == user_id
    assert payload[EMAIL] == email


def test_decode_access_token_expired():
    """Test decoding an expired access token."""
    user_id = "test-user-id"
    email = "test@example.com"
    
    # Create an expired token manually
    expire = datetime.utcnow() - timedelta(seconds=1)  # Expired 1 second ago
    to_encode = {
        USER_ID: user_id,
        EMAIL: email,
        "exp": expire.timestamp(),
        "iat": datetime.utcnow().timestamp()
    }
    expired_token = jwt.encode(to_encode, TEST_SECRET, algorithm=JWT_ALGORITHM)
    
    # Try to decode the expired token
    payload = decode_access_token(expired_token)
    
    # Should return None for expired token
    assert payload is None


def test_validate_token_signature_valid():
    """Test validating the signature of a valid token."""
    user_id = "test-user-id"
    email = "test@example.com"
    
    # Create a token
    token = create_access_token(user_id, email)
    
    # Validate the token signature
    is_valid = validate_token_signature(token)
    
    # Should be valid
    assert is_valid is True


def test_validate_token_signature_invalid():
    """Test validating the signature of an invalid token."""
    # Create a token with a different secret
    different_secret = "different-secret"
    user_id = "test-user-id"
    email = "test@example.com"
    
    # Create a token with different secret
    tampered_token = jwt.encode(
        {USER_ID: user_id, EMAIL: email}, 
        different_secret, 
        algorithm=JWT_ALGORITHM
    )
    
    # Validate the token signature with the correct secret
    is_valid = validate_token_signature(tampered_token)
    
    # Should be invalid
    assert is_valid is False


def test_get_token_payload_valid():
    """Test getting the payload from a valid token."""
    user_id = "test-user-id"
    email = "test@example.com"
    
    # Create a token
    token = create_access_token(user_id, email)
    
    # Get the payload
    payload = get_token_payload(token)
    
    # Verify the payload
    assert payload is not None
    assert payload[USER_ID] == user_id
    assert payload[EMAIL] == email


def test_verify_jwt_valid():
    """Test verifying a valid JWT."""
    user_id = "test-user-id"
    email = "test@example.com"
    
    # Create a token
    token = create_access_token(user_id, email)
    
    # Verify the token
    payload = verify_jwt(token)
    
    # Verify the payload
    assert payload is not None
    assert payload[USER_ID] == user_id
    assert payload[EMAIL] == email


def test_verify_jwt_expired():
    """Test verifying an expired JWT."""
    # Create an expired token manually
    expire = datetime.utcnow() - timedelta(seconds=1)  # Expired 1 second ago
    to_encode = {
        USER_ID: "test-user-id",
        EMAIL: "test@example.com",
        "exp": expire.timestamp(),
        "iat": datetime.utcnow().timestamp()
    }
    expired_token = jwt.encode(to_encode, TEST_SECRET, algorithm=JWT_ALGORITHM)
    
    # Verify the expired token
    payload = verify_jwt(expired_token)
    
    # Should return None for expired token
    assert payload is None


def test_verify_jwt_invalid():
    """Test verifying an invalid JWT."""
    # Create a token with a different secret
    different_secret = "different-secret"
    tampered_token = jwt.encode(
        {USER_ID: "test-user-id", EMAIL: "test@example.com"}, 
        different_secret, 
        algorithm=JWT_ALGORITHM
    )
    
    # Verify the tampered token
    payload = verify_jwt(tampered_token)
    
    # Should return None for invalid token
    assert payload is None


if __name__ == "__main__":
    pytest.main([__file__])