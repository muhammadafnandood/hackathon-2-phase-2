---
name: auth-skill
description: Build secure authentication systems with signup, signin, password hashing, JWT tokens, and Better Auth integration. Designed for modern web applications.
---

# Auth Skill Design

## Instructions

### 1. Core Authentication
- Implement user signup and signin flows
- Validate user credentials securely
- Handle authentication errors gracefully

### 2. Security
- Hash passwords using secure algorithms (bcrypt or argon2)
- Never store plain-text passwords
- Use environment variables for secrets
- Protect against common auth vulnerabilities

### 3. Token Management
- Generate JWT access tokens
- Implement token expiration
- Verify tokens on protected routes
- Support refresh tokens if required

### 4. Better Auth Integration
- Configure Better Auth properly
- Integrate signup and signin flows
- Use middleware for route protection
- Support session and token validation

## Best Practices
- Keep JWT payloads minimal
- Use HTTPS-only cookies when possible
- Implement rate limiting for auth routes
- Follow least-privilege access control
- Design APIs to be frontend- and mobile-friendly

## Example Structure
```js
// Signup
POST /auth/signup
{
  "email": "user@example.com",
  "password": "securePassword"
}

// Signin
POST /auth/signin
{
  "email": "user@example.com",
  "password": "securePassword"
}

// Protected Route
GET /dashboard
Authorization: Bearer <JWT_TOKEN>
