"""API endpoints for task management with user isolation enforcement."""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import List, Optional
from sqlmodel import select
from datetime import datetime
import logging

from models.task_models import Task, TaskRead, TaskCreate, TaskUpdate, User
from middleware.jwt_auth_middleware import get_current_user, verify_user_owns_resource
from database.session import get_async_session
from services.task_service import (
    create_task_in_db,
    get_task_from_db,
    update_task_in_db,
    delete_task_from_db,
    get_tasks_for_user_from_db
)
from lib.auth_error_messages import insufficient_permissions_error


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


router = APIRouter(prefix="/api/{user_id}")


@router.get("/tasks", response_model=List[TaskRead])
async def get_tasks(
    user_id: str,
    current_user: dict = Depends(get_current_user),
    limit: int = Query(50, ge=1, le=100),
    offset: int = Query(0, ge=0),
    session=Depends(get_async_session)
):
    """
    Retrieve all tasks for the specified user.
    
    Args:
        user_id: The ID of the user whose tasks to retrieve
        current_user: The authenticated user (from JWT)
        limit: Maximum number of tasks to return
        offset: Number of tasks to skip
        session: Database session
        
    Returns:
        List of tasks belonging to the user
    """
    # Verify that the user_id in the path matches the user_id in the JWT
    if not verify_user_owns_resource(current_user["user_id"], user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in path does not match JWT user ID"
        )
    
    # Use service layer to get tasks
    tasks = await get_tasks_for_user_from_db(user_id, limit, offset, session)
    
    return tasks


@router.post("/tasks", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
async def create_task(
    user_id: str,
    task: TaskCreate,
    current_user: dict = Depends(get_current_user),
    session=Depends(get_async_session)
):
    """
    Create a new task for the specified user.
    
    Args:
        user_id: The ID of the user creating the task
        task: Task data to create
        current_user: The authenticated user (from JWT)
        session: Database session
        
    Returns:
        Created task with assigned ID
    """
    # Verify that the user_id in the path matches the user_id in the JWT
    if not verify_user_owns_resource(current_user["user_id"], user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in path does not match JWT user ID"
        )
    
    # Verify that the user_id in the request matches the authenticated user
    if task.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Task user_id does not match authenticated user"
        )
    
    # Use service layer to create task
    db_task = await create_task_in_db(task, session)
    
    return db_task


@router.get("/tasks/{task_id}", response_model=TaskRead)
async def get_task(
    user_id: str,
    task_id: str,
    current_user: dict = Depends(get_current_user),
    session=Depends(get_async_session)
):
    """
    Retrieve a specific task for the specified user.
    
    Args:
        user_id: The ID of the user whose task to retrieve
        task_id: The ID of the task to retrieve
        current_user: The authenticated user (from JWT)
        session: Database session
        
    Returns:
        The requested task
    """
    # Verify that the user_id in the path matches the user_id in the JWT
    if not verify_user_owns_resource(current_user["user_id"], user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in path does not match JWT user ID"
        )
    
    # Use service layer to get task
    task = await get_task_from_db(task_id, user_id, session)
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return task


@router.put("/tasks/{task_id}", response_model=TaskRead)
async def update_task(
    user_id: str,
    task_id: str,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session=Depends(get_async_session)
):
    """
    Update a task for the specified user.
    
    Args:
        user_id: The ID of the user whose task to update
        task_id: The ID of the task to update
        task_update: Updated task data
        current_user: The authenticated user (from JWT)
        session: Database session
        
    Returns:
        Updated task
    """
    # Verify that the user_id in the path matches the user_id in the JWT
    if not verify_user_owns_resource(current_user["user_id"], user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in path does not match JWT user ID"
        )
    
    # Use service layer to update task
    updated_task = await update_task_in_db(task_id, user_id, task_update, session)
    
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return updated_task


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(
    user_id: str,
    task_id: str,
    current_user: dict = Depends(get_current_user),
    session=Depends(get_async_session)
):
    """
    Delete a task for the specified user.
    
    Args:
        user_id: The ID of the user whose task to delete
        task_id: The ID of the task to delete
        current_user: The authenticated user (from JWT)
        session: Database session
    """
    # Verify that the user_id in the path matches the user_id in the JWT
    if not verify_user_owns_resource(current_user["user_id"], user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in path does not match JWT user ID"
        )
    
    # Use service layer to delete task
    success = await delete_task_from_db(task_id, user_id, session)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return


@router.patch("/tasks/{task_id}/complete", response_model=TaskRead)
async def toggle_task_completion(
    user_id: str,
    task_id: str,
    task_update: TaskUpdate,
    current_user: dict = Depends(get_current_user),
    session=Depends(get_async_session)
):
    """
    Toggle completion status of a task for the specified user.
    
    Args:
        user_id: The ID of the user whose task to update
        task_id: The ID of the task to update
        task_update: Updated completion status
        current_user: The authenticated user (from JWT)
        session: Database session
        
    Returns:
        Updated task
    """
    # Verify that the user_id in the path matches the user_id in the JWT
    if not verify_user_owns_resource(current_user["user_id"], user_id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User ID in path does not match JWT user ID"
        )
    
    # Validate that the update contains the completed field
    if task_update.completed is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Field 'completed' is required for this operation"
        )
    
    # Use service layer to update task
    updated_task = await update_task_in_db(task_id, user_id, task_update, session)
    
    if not updated_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return updated_task