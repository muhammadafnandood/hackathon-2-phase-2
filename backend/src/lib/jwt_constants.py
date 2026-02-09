"""Constants for JWT claims."""

# JWT claim names
USER_ID = "user_id"
EMAIL = "email"
EXPIRATION = "exp"
ISSUED_AT = "iat"
JWT_ID = "jti"

# Default expiration time (7 days in seconds)
DEFAULT_JWT_EXPIRATION = 7 * 24 * 60 * 60  # 7 days in seconds

# JWT algorithm
JWT_ALGORITHM = "HS256"

# Token type
TOKEN_TYPE = "Bearer"