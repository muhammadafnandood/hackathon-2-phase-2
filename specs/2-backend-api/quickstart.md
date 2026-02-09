# Quickstart Guide: Backend REST API & Data Layer

## Overview
This guide explains how to set up and run the backend REST API for the multi-user task management application with Neon PostgreSQL and JWT authentication.

## Prerequisites
- Python 3.11+
- pip package manager
- Neon PostgreSQL account and database
- BETTER_AUTH_SECRET for JWT verification

## Environment Setup

### 1. Set up environment variables
Create a `.env` file in the backend root directory:

```env
# Database configuration
DATABASE_URL=postgresql+asyncpg://username:password@ep-xxx.us-east-1.aws.neon.tech/dbname?sslmode=require

# JWT configuration
BETTER_AUTH_SECRET=your-super-secret-jwt-key-here-make-it-long-and-random

# Application configuration
HOST=0.0.0.0
PORT=8000
DEBUG=false
```

### 2. Install dependencies
```bash
cd backend
pip install -r requirements.txt
```

Or install directly:
```bash
pip install fastapi uvicorn sqlmodel python-jose[cryptography] python-dotenv asyncpg
```

## Database Setup

### 1. Initialize the database
The application will automatically create tables if they don't exist on startup.

### 2. Run migrations (if needed)
```bash
# This would be implemented as a management command
python -m scripts.migrate
```

## Running the Application

### 1. Development mode
```bash
cd backend
uvicorn src.main:app --reload --port 8000
```

### 2. Production mode
```bash
cd backend
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## API Usage

### 1. Authentication
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

### 2. Example requests
```bash
# Get user's tasks
curl -X GET "http://localhost:8000/api/user123/tasks" \
  -H "Authorization: Bearer your-jwt-token-here"

# Create a new task
curl -X POST "http://localhost:8000/api/user123/tasks" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-jwt-token-here" \
  -d '{"title": "New Task", "description": "Task description"}'

# Update a task
curl -X PUT "http://localhost:8000/api/user123/tasks/task456" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-jwt-token-here" \
  -d '{"title": "Updated Task", "completed": true}'

# Toggle task completion
curl -X PATCH "http://localhost:8000/api/user123/tasks/task456/complete" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-jwt-token-here" \
  -d '{"completed": true}'

# Delete a task
curl -X DELETE "http://localhost:8000/api/user123/tasks/task456" \
  -H "Authorization: Bearer your-jwt-token-here"
```

## Testing

### 1. Run unit tests
```bash
cd backend
pytest tests/
```

### 2. Run integration tests
```bash
cd backend
pytest tests/integration/
```

## Configuration

### Database Connection Settings
- Uses asyncpg for asynchronous PostgreSQL operations
- Connection pooling is handled automatically by asyncpg
- SSL is enabled by default for Neon PostgreSQL

### JWT Verification Settings
- Algorithm: HS256
- Secret: Retrieved from BETTER_AUTH_SECRET environment variable
- Expiration: Verified automatically during token validation

## Troubleshooting

### Common Issues:
1. **Database connection errors**: Verify DATABASE_URL is correct and database is accessible
2. **JWT validation errors**: Ensure BETTER_AUTH_SECRET matches the one used to sign tokens
3. **User isolation errors**: Verify that user_id in URL path matches user_id in JWT
4. **Migration issues**: Ensure database user has sufficient privileges

### Debugging Tips:
- Enable DEBUG mode to get more detailed error messages
- Check application logs for detailed error information
- Verify environment variables are properly loaded
- Confirm JWT tokens have the required claims (user_id, email)