"""Test suite for the task management API."""

import pytest
import asyncio
from fastapi.testclient import TestClient
from sqlmodel import SQLModel, create_engine
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.pool import StaticPool
from unittest.mock import AsyncMock, MagicMock

from src.main import app
from src.database.session import get_async_session
from src.models.task_models import User, Task


# Create a test database engine
TEST_DATABASE_URL = "sqlite+aiosqlite:///:memory:"
test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)


async def override_get_async_session():
    """Override the database session for testing."""
    async with AsyncSession(test_engine) as session:
        yield session


@pytest.fixture(scope="module")
def client():
    """Create a test client for the API."""
    app.dependency_overrides[get_async_session] = override_get_async_session
    with TestClient(app) as test_client:
        yield test_client


@pytest.mark.asyncio
async def test_create_task(client):
    """Test creating a new task."""
    # Mock JWT token for authentication
    headers = {
        "Authorization": "Bearer fake-jwt-token",
        "Content-Type": "application/json"
    }
    
    # Mock user ID in the path
    user_id = "test-user-id"
    
    # Task data to create
    task_data = {
        "title": "Test Task",
        "description": "This is a test task",
        "user_id": user_id
    }
    
    # Make the request
    response = client.post(f"/api/{user_id}/tasks", json=task_data, headers=headers)
    
    # Assertions
    assert response.status_code == 201
    response_data = response.json()
    assert response_data["title"] == "Test Task"
    assert response_data["description"] == "This is a test task"
    assert response_data["user_id"] == user_id
    assert response_data["completed"] is False


@pytest.mark.asyncio
async def test_get_tasks(client):
    """Test retrieving tasks for a user."""
    # Mock JWT token for authentication
    headers = {
        "Authorization": "Bearer fake-jwt-token"
    }
    
    # Mock user ID in the path
    user_id = "test-user-id"
    
    # Make the request
    response = client.get(f"/api/{user_id}/tasks", headers=headers)
    
    # Assertions
    assert response.status_code == 200
    response_data = response.json()
    assert isinstance(response_data, list)


@pytest.mark.asyncio
async def test_get_task(client):
    """Test retrieving a specific task."""
    # Mock JWT token for authentication
    headers = {
        "Authorization": "Bearer fake-jwt-token"
    }
    
    # Mock user ID and task ID in the path
    user_id = "test-user-id"
    task_id = "nonexistent-task-id"
    
    # Make the request
    response = client.get(f"/api/{user_id}/tasks/{task_id}", headers=headers)
    
    # For a nonexistent task, we expect a 404
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_update_task(client):
    """Test updating a task."""
    # Mock JWT token for authentication
    headers = {
        "Authorization": "Bearer fake-jwt-token",
        "Content-Type": "application/json"
    }
    
    # Mock user ID and task ID in the path
    user_id = "test-user-id"
    task_id = "nonexistent-task-id"
    
    # Task update data
    update_data = {
        "title": "Updated Task Title",
        "completed": True
    }
    
    # Make the request
    response = client.put(f"/api/{user_id}/tasks/{task_id}", json=update_data, headers=headers)
    
    # For a nonexistent task, we expect a 404
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_delete_task(client):
    """Test deleting a task."""
    # Mock JWT token for authentication
    headers = {
        "Authorization": "Bearer fake-jwt-token"
    }
    
    # Mock user ID and task ID in the path
    user_id = "test-user-id"
    task_id = "nonexistent-task-id"
    
    # Make the request
    response = client.delete(f"/api/{user_id}/tasks/{task_id}", headers=headers)
    
    # For a nonexistent task, we expect a 404
    assert response.status_code == 404


@pytest.mark.asyncio
async def test_toggle_task_completion(client):
    """Test toggling task completion status."""
    # Mock JWT token for authentication
    headers = {
        "Authorization": "Bearer fake-jwt-token",
        "Content-Type": "application/json"
    }
    
    # Mock user ID and task ID in the path
    user_id = "test-user-id"
    task_id = "nonexistent-task-id"
    
    # Completion toggle data
    completion_data = {
        "completed": True
    }
    
    # Make the request
    response = client.patch(f"/api/{user_id}/tasks/{task_id}/complete", json=completion_data, headers=headers)
    
    # For a nonexistent task, we expect a 404
    assert response.status_code == 404


def test_health_check(client):
    """Test the health check endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


if __name__ == "__main__":
    pytest.main([__file__])