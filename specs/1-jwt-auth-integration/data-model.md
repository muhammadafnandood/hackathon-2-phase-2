# Data Model: JWT Authentication Integration

## JWT Token Structure

### JWT Payload Claims
- **user_id** (string): Unique identifier for the authenticated user
  - Format: UUID string
  - Required: Yes
  - Purpose: Used for user identification and authorization checks

- **email** (string): Email address of the authenticated user
  - Format: Valid email format
  - Required: Yes
  - Purpose: User identification and communication

- **exp** (number): Unix timestamp for token expiration
  - Format: Numeric timestamp
  - Required: Yes
  - Purpose: Automatic token expiration enforcement

- **iat** (number): Unix timestamp for token issuance
  - Format: Numeric timestamp
  - Required: Yes
  - Purpose: Track token age

- **jti** (string): JWT ID for token identification (optional)
  - Format: Unique identifier
  - Required: No
  - Purpose: Token revocation tracking if needed

## User Identity Object
- **user_id** (string): Unique identifier extracted from JWT
  - Source: JWT payload user_id claim
  - Usage: Authorization and user isolation checks

- **email** (string): Email address extracted from JWT
  - Source: JWT payload email claim
  - Usage: User identification in logs and responses

- **authenticated** (boolean): Authentication status
  - Source: Successful JWT verification
  - Usage: Request processing decisions

## Validation Rules
- JWT signature must be valid using shared secret
- Token must not be expired (exp claim must be in the future)
- user_id in JWT must match user_id in request path for user-specific operations
- Required claims (user_id, email, exp) must be present

## State Transitions
- **Unauthenticated** → **Authenticated**: When valid JWT is presented and verified
- **Authenticated** → **Unauthenticated**: When JWT is invalid, expired, or missing