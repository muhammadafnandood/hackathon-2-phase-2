# JWT Authentication Setup Guide

## Overview
This guide explains how to set up and use the JWT-based authentication system for the multi-user task application.

## Prerequisites
- Node.js 18+ for frontend
- Python 3.11+ for backend
- Better Auth configured on frontend
- FastAPI backend with JWT middleware

## Environment Setup

### 1. Set up the shared secret
Create a strong secret key for JWT signing and verification:

```bash
# Generate a strong secret (at least 32 characters)
openssl rand -base64 32
```

Set the environment variable in both frontend and backend:

```env
# Backend (.env)
BETTER_AUTH_SECRET=your-generated-secret-here
DATABASE_URL=postgresql://localhost/task_app
DEBUG=true

# Frontend (.env)
NEXT_PUBLIC_BASE_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-generated-secret-here
NEXTAUTH_URL=http://localhost:3000
```

### 2. Install dependencies
Frontend:
```bash
npm install @better-auth/react @better-auth/next better-auth axios jsonwebtoken jwt-decode
```

Backend:
```bash
pip install fastapi uvicorn python-jose[cryptography] passlib[bcrypt] python-dotenv sqlmodel httpx
```

## Frontend Setup

### 1. Configure Better Auth
```javascript
// src/lib/better-auth-config.js
import { betterAuth } from "better-auth";

export const auth = betterAuth({
  secret: process.env.BETTER_AUTH_SECRET,
  database: {
    provider: 'sqlite',
    url: process.env.DATABASE_URL,
  },
  jwt: {
    secret: process.env.BETTER_AUTH_SECRET,
    expiresIn: '7d', // 7 days expiry
  },
  emailAndPassword: {
    enabled: true,
  }
});
```

### 2. Use the authentication service
```javascript
// Example usage in a component
import AuthService from '../lib/auth-service';

// Login
await AuthService.login(email, password);

// Check if authenticated
if (AuthService.isAuthenticated()) {
  // User is logged in
}

// Get user info
const user = AuthService.getUser();

// Logout
await AuthService.logout();
```

### 3. API Client with JWT
The API client automatically attaches JWT tokens to requests:

```javascript
import apiClient from '../lib/api-client';

// Make authenticated requests - token is automatically attached
const response = await apiClient.get('/api/user/tasks');
```

## Backend Setup

### 1. JWT Middleware
The authentication middleware verifies JWT tokens and extracts user information:

```python
from middleware.auth_middleware import get_current_user

@app.get("/api/{user_id}/tasks")
async def get_tasks(
    user_id: str, 
    current_user: dict = Depends(get_current_user)
):
    # current_user contains user_id and email from JWT
    # user_id in path is verified against JWT user_id
    pass
```

### 2. Protected Endpoints
All user-specific endpoints validate that the user_id in the path matches the user_id in the JWT:

```python
from services.user_isolation_service import enforce_user_isolation

# This check is performed automatically in all user-specific endpoints
enforce_user_isolation(jwt_user_id, request_user_id)
```

## Token Expiration Handling

### Frontend
- Tokens are checked for expiration before each API request
- If a token is expired, the user is automatically redirected to the login page
- A token refresh service monitors token expiration and can trigger refreshes

### Backend
- Tokens are validated for expiration during each request
- Expired tokens result in 401 Unauthorized responses

## Security Measures

### Headers
Security headers are automatically applied to all responses:
- Strict-Transport-Security
- X-Content-Type-Options
- X-Frame-Options
- X-XSS-Protection

### Logging
Authentication events are logged for security monitoring:
- Successful/failed logins
- Token creations/verifications
- Unauthorized access attempts

## Error Handling

Common error responses:
- 401 Unauthorized: Invalid or missing JWT token
- 403 Forbidden: User ID mismatch
- 404 Not Found: Resource not found

## Testing

### Manual Testing
1. Register/login to get a JWT token
2. Make API requests with the token
3. Try making requests with invalid/expired tokens
4. Verify that user isolation is enforced

### Automated Testing
Unit and integration tests are available in the tests/ directory.

## Troubleshooting

### Common Issues:
1. **Token not being sent with requests**: Check that the API client is properly configured
2. **401 errors on valid tokens**: Verify that the BETTER_AUTH_SECRET is identical in frontend and backend
3. **User ID mismatch errors**: Ensure the user_id in the request path matches the user_id in the JWT
4. **Expired token errors**: Check that the token hasn't exceeded its 7-day expiry

### Debugging Tips:
- Log JWT payloads (temporarily) to verify contents
- Check environment variables are properly loaded
- Verify token format is "Bearer [token]"