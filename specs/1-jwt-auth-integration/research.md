# Research: JWT Authentication Integration

## Decision: JWT Implementation Approach
**Rationale**: Using Better Auth for frontend JWT token issuance and FastAPI middleware for backend verification provides a clean separation of concerns while maintaining security. Better Auth handles the complexities of authentication flows while FastAPI middleware handles token validation.

## Decision: JWT Claims Structure
**Rationale**: Including user_id, email, and expiry in JWT payload provides necessary information for backend authorization while keeping tokens reasonably sized. The user_id enables user isolation checks, email provides identification, and expiry ensures security.

## Decision: Token Storage Strategy
**Rationale**: Storing JWT tokens in httpOnly cookies via Better Auth provides protection against XSS attacks while maintaining ease of use. Tokens will be automatically sent with API requests.

## Decision: Shared Secret Management
**Rationale**: Using BETTER_AUTH_SECRET environment variable for both frontend and backend ensures consistent token signing and verification while keeping secrets out of code.

## Decision: Token Expiration Policy
**Rationale**: Default 7-day expiry balances security (limiting window of compromise) with user experience (not requiring frequent re-authentication). This can be adjusted later if needed.

## Decision: API Authorization Pattern
**Rationale**: Verifying that user_id in request path matches JWT identity ensures user isolation and prevents unauthorized data access. This pattern will be applied consistently across all user-specific endpoints.