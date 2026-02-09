# Quickstart Guide: JWT Authentication Integration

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
# Frontend (.env.local)
BETTER_AUTH_SECRET=your-generated-secret-here

# Backend (.env)
BETTER_AUTH_SECRET=your-generated-secret-here
```

### 2. Install dependencies
Frontend:
```bash
npm install @better-auth/react @better-auth/next
```

Backend:
```bash
pip install python-jose[cryptography] python-dotenv
```

## Frontend Setup

### 1. Configure Better Auth for JWT
```javascript
// lib/auth.js
import { initClient } from "@better-auth/react";
import { nextClient } from "@better-auth/next";

export const auth = initClient(
  {
    baseURL: process.env.NEXT_PUBLIC_BASE_URL || "http://localhost:3000",
    // JWT configuration
    jwt: {
      secret: process.env.BETTER_AUTH_SECRET,
      expiresIn: "7d", // 7 days expiry
    },
  },
  [nextClient()]
);
```

### 2. Implement API client with JWT attachment
```javascript
// lib/api-client.js
const apiClient = async (endpoint, options = {}) => {
  const token = localStorage.getItem('auth-token'); // or however you store the JWT
  
  const headers = {
    'Content-Type': 'application/json',
    ...options.headers,
  };

  // Attach JWT token to all requests
  if (token) {
    headers.Authorization = `Bearer ${token}`;
  }

  const response = await fetch(`/api${endpoint}`, {
    ...options,
    headers,
  });

  if (response.status === 401) {
    // Handle unauthorized - redirect to login
    window.location.href = '/login';
    return;
  }

  return response;
};
```

## Backend Setup

### 1. Create JWT verification middleware
```python
# middleware/jwt_middleware.py
from fastapi import HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Dict
import os

security = HTTPBearer()

def verify_jwt(token: str) -> Dict[str, str]:
    """
    Verify JWT token and return decoded payload
    """
    secret = os.getenv("BETTER_AUTH_SECRET")
    if not secret:
        raise HTTPException(status_code=500, detail="Server misconfiguration")
    
    try:
        payload = jwt.decode(token, secret, algorithms=["HS256"])
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    """
    Dependency to get current user from JWT
    """
    token = credentials.credentials
    user_data = verify_jwt(token)
    
    # Verify required claims exist
    if not user_data.get("user_id") or not user_data.get("email"):
        raise HTTPException(status_code=401, detail="Invalid token claims")
        
    return user_data
```

### 2. Apply JWT verification to protected endpoints
```python
# api/task_routes.py
from fastapi import APIRouter, Depends
from middleware.jwt_middleware import get_current_user

router = APIRouter(prefix="/api/{user_id}")

@router.get("/tasks")
async def get_tasks(user_id: str, current_user: dict = Depends(get_current_user)):
    # Verify user_id in path matches JWT user_id
    if current_user["user_id"] != user_id:
        raise HTTPException(status_code=403, detail="User ID mismatch")
    
    # Return user's tasks
    return {"tasks": []}  # Implementation would fetch from DB
```

## Testing the Integration

### 1. Test login and token issuance
```bash
# Login request
curl -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password"}'
```

### 2. Test protected endpoint access
```bash
# Get user's tasks using JWT
curl -X GET http://localhost:3001/api/123e4567-e89b-12d3-a456-426614174000/tasks \
  -H "Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

### 3. Test unauthorized access
```bash
# Attempt to access without token
curl -X GET http://localhost:3001/api/123e4567-e89b-12d3-a456-426614174000/tasks
# Should return 401 Unauthorized
```

## Troubleshooting

### Common Issues:
1. **Token not being sent with requests**: Check that the API client is properly attaching the Authorization header
2. **401 errors on valid tokens**: Verify that the BETTER_AUTH_SECRET is identical in frontend and backend
3. **User ID mismatch errors**: Ensure the user_id in the request path matches the user_id in the JWT
4. **Expired token errors**: Check that the token hasn't exceeded its 7-day expiry

### Debugging Tips:
- Log JWT payloads (temporarily) to verify contents
- Check environment variables are properly loaded
- Verify token format is "Bearer [token]"