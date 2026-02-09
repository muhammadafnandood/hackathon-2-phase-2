# API Contract: JWT Authentication

## Authentication Endpoints

### POST /api/auth/login
Authenticate user and return JWT token

**Request**:
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

**Headers**:
- Content-Type: application/json

**Response 200**:
```json
{
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "user_id": "123e4567-e89b-12d3-a456-426614174000",
    "email": "user@example.com"
  },
  "expires_in": 604800
}
```

**Response 401**:
```json
{
  "error": "Invalid credentials"
}
```

## Protected Task Management Endpoints

### GET /api/{user_id}/tasks
Retrieve all tasks for authenticated user

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id: The ID of the authenticated user (must match JWT user_id)

**Response 200**:
```json
{
  "tasks": [
    {
      "id": "task-123",
      "title": "Sample Task",
      "completed": false,
      "created_at": "2023-01-01T00:00:00Z"
    }
  ]
}
```

**Response 401**:
```json
{
  "error": "Unauthorized: Invalid or missing JWT token"
}
```

**Response 403**:
```json
{
  "error": "Forbidden: User ID mismatch"
}
```

### POST /api/{user_id}/tasks
Create a new task for authenticated user

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id: The ID of the authenticated user (must match JWT user_id)

**Request Body**:
```json
{
  "title": "New Task",
  "description": "Task description"
}
```

**Response 201**:
```json
{
  "id": "task-456",
  "title": "New Task",
  "completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "user_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

### GET /api/{user_id}/tasks/{id}
Retrieve specific task for authenticated user

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id: The ID of the authenticated user (must match JWT user_id)
- id: The ID of the task

**Response 200**:
```json
{
  "id": "task-123",
  "title": "Sample Task",
  "description": "Task description",
  "completed": false,
  "created_at": "2023-01-01T00:00:00Z",
  "user_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

### PUT /api/{user_id}/tasks/{id}
Update a task for authenticated user

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id: The ID of the authenticated user (must match JWT user_id)
- id: The ID of the task

**Request Body**:
```json
{
  "title": "Updated Task",
  "description": "Updated description",
  "completed": true
}
```

**Response 200**:
```json
{
  "id": "task-123",
  "title": "Updated Task",
  "description": "Updated description",
  "completed": true,
  "updated_at": "2023-01-01T00:00:00Z",
  "user_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

### DELETE /api/{user_id}/tasks/{id}
Delete a task for authenticated user

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id: The ID of the authenticated user (must match JWT user_id)
- id: The ID of the task

**Response 204**: Task deleted successfully

### PATCH /api/{user_id}/tasks/{id}/complete
Toggle completion status of a task

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id: The ID of the authenticated user (must match JWT user_id)
- id: The ID of the task

**Request Body**:
```json
{
  "completed": true
}
```

**Response 200**:
```json
{
  "id": "task-123",
  "title": "Sample Task",
  "completed": true,
  "updated_at": "2023-01-01T00:00:00Z",
  "user_id": "123e4567-e89b-12d3-a456-426614174000"
}
```

## Common Error Responses

### 401 Unauthorized
```json
{
  "error": "Unauthorized: Invalid or missing JWT token"
}
```

### 403 Forbidden
```json
{
  "error": "Forbidden: User ID mismatch"
}
```

### 404 Not Found
```json
{
  "error": "Resource not found"
}
```

## JWT Token Format

The JWT token follows the standard format with three parts separated by dots:
- Header: Contains algorithm and token type
- Payload: Contains user_id, email, and expiration
- Signature: Signed with shared secret

Example payload:
```json
{
  "user_id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "user@example.com",
  "exp": 1672531200,
  "iat": 1671926400
}
```