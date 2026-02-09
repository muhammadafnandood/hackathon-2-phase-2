# API Contract: Backend REST API for Task Management

## Authentication

All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer <jwt_token>
```

## Base URL
```
https://api.yourdomain.com
```

## Endpoints

### GET /api/{user_id}/tasks
Retrieve all tasks for the specified user

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id (string, required): The ID of the user whose tasks to retrieve

**Query Parameters**:
- limit (integer, optional): Maximum number of tasks to return (default: 50)
- offset (integer, optional): Number of tasks to skip (default: 0)

**Response 200**:
```json
{
  "tasks": [
    {
      "id": "task-uuid-string",
      "title": "Task title",
      "description": "Task description",
      "completed": false,
      "user_id": "user-uuid-string",
      "created_at": "2023-01-01T00:00:00Z",
      "updated_at": "2023-01-01T00:00:00Z"
    }
  ],
  "total_count": 1,
  "limit": 50,
  "offset": 0
}
```

**Response 401**: Unauthorized - Invalid or missing JWT token
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing JWT token"
}
```

**Response 403**: Forbidden - User ID mismatch
```json
{
  "error": "Forbidden",
  "message": "User ID in path does not match JWT user ID"
}
```

**Response 500**: Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```

---

### POST /api/{user_id}/tasks
Create a new task for the specified user

**Headers**:
- Content-Type: application/json
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id (string, required): The ID of the user creating the task

**Request Body**:
```json
{
  "title": "Task title",
  "description": "Task description"
}
```

**Response 201**:
```json
{
  "id": "task-uuid-string",
  "title": "Task title",
  "description": "Task description",
  "completed": false,
  "user_id": "user-uuid-string",
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

**Response 400**: Bad Request - Invalid input
```json
{
  "error": "Bad Request",
  "message": "Validation error",
  "details": [
    {
      "field": "title",
      "message": "Field required"
    }
  ]
}
```

**Response 401**: Unauthorized - Invalid or missing JWT token
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing JWT token"
}
```

**Response 403**: Forbidden - User ID mismatch
```json
{
  "error": "Forbidden",
  "message": "User ID in path does not match JWT user ID"
}
```

**Response 500**: Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```

---

### GET /api/{user_id}/tasks/{id}
Retrieve a specific task for the specified user

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id (string, required): The ID of the user whose task to retrieve
- id (string, required): The ID of the task to retrieve

**Response 200**:
```json
{
  "id": "task-uuid-string",
  "title": "Task title",
  "description": "Task description",
  "completed": false,
  "user_id": "user-uuid-string",
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-01T00:00:00Z"
}
```

**Response 401**: Unauthorized - Invalid or missing JWT token
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing JWT token"
}
```

**Response 403**: Forbidden - User ID mismatch
```json
{
  "error": "Forbidden",
  "message": "User ID in path does not match JWT user ID"
}
```

**Response 404**: Not Found - Task does not exist
```json
{
  "error": "Not Found",
  "message": "Task not found"
}
```

**Response 500**: Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```

---

### PUT /api/{user_id}/tasks/{id}
Update a specific task for the specified user

**Headers**:
- Content-Type: application/json
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id (string, required): The ID of the user whose task to update
- id (string, required): The ID of the task to update

**Request Body**:
```json
{
  "title": "Updated task title",
  "description": "Updated task description",
  "completed": true
}
```

**Response 200**:
```json
{
  "id": "task-uuid-string",
  "title": "Updated task title",
  "description": "Updated task description",
  "completed": true,
  "user_id": "user-uuid-string",
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-02T00:00:00Z"
}
```

**Response 400**: Bad Request - Invalid input
```json
{
  "error": "Bad Request",
  "message": "Validation error",
  "details": [
    {
      "field": "title",
      "message": "Field required"
    }
  ]
}
```

**Response 401**: Unauthorized - Invalid or missing JWT token
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing JWT token"
}
```

**Response 403**: Forbidden - User ID mismatch
```json
{
  "error": "Forbidden",
  "message": "User ID in path does not match JWT user ID"
}
```

**Response 404**: Not Found - Task does not exist
```json
{
  "error": "Not Found",
  "message": "Task not found"
}
```

**Response 500**: Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```

---

### DELETE /api/{user_id}/tasks/{id}
Delete a specific task for the specified user

**Headers**:
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id (string, required): The ID of the user whose task to delete
- id (string, required): The ID of the task to delete

**Response 204**: No Content - Task successfully deleted

**Response 401**: Unauthorized - Invalid or missing JWT token
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing JWT token"
}
```

**Response 403**: Forbidden - User ID mismatch
```json
{
  "error": "Forbidden",
  "message": "User ID in path does not match JWT user ID"
}
```

**Response 404**: Not Found - Task does not exist
```json
{
  "error": "Not Found",
  "message": "Task not found"
}
```

**Response 500**: Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```

---

### PATCH /api/{user_id}/tasks/{id}/complete
Toggle the completion status of a specific task for the specified user

**Headers**:
- Content-Type: application/json
- Authorization: Bearer {jwt_token}

**Path Parameters**:
- user_id (string, required): The ID of the user whose task to update
- id (string, required): The ID of the task to update

**Request Body**:
```json
{
  "completed": true
}
```

**Response 200**:
```json
{
  "id": "task-uuid-string",
  "title": "Task title",
  "description": "Task description",
  "completed": true,
  "user_id": "user-uuid-string",
  "created_at": "2023-01-01T00:00:00Z",
  "updated_at": "2023-01-02T00:00:00Z"
}
```

**Response 400**: Bad Request - Invalid input
```json
{
  "error": "Bad Request",
  "message": "Validation error",
  "details": [
    {
      "field": "completed",
      "message": "Field required"
    }
  ]
}
```

**Response 401**: Unauthorized - Invalid or missing JWT token
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing JWT token"
}
```

**Response 403**: Forbidden - User ID mismatch
```json
{
  "error": "Forbidden",
  "message": "User ID in path does not match JWT user ID"
}
```

**Response 404**: Not Found - Task does not exist
```json
{
  "error": "Not Found",
  "message": "Task not found"
}
```

**Response 500**: Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```

## Common Error Responses

### 401 Unauthorized
```json
{
  "error": "Unauthorized",
  "message": "Invalid or missing JWT token"
}
```

### 403 Forbidden
```json
{
  "error": "Forbidden",
  "message": "User ID in path does not match JWT user ID"
}
```

### 404 Not Found
```json
{
  "error": "Not Found",
  "message": "Resource not found"
}
```

### 422 Validation Error
```json
{
  "error": "Validation Error",
  "message": "Request validation failed",
  "details": [
    {
      "field": "field_name",
      "message": "Error description"
    }
  ]
}
```

### 500 Internal Server Error
```json
{
  "error": "Internal Server Error",
  "message": "An unexpected error occurred"
}
```