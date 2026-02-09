"""Database service layer with transaction handling and error management."""

from typing import Optional
from sqlmodel import select
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException, status
import logging

from models.task_models import Task, TaskCreate, TaskUpdate, User
from database.session import get_async_session


# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def create_task_in_db(task_data: TaskCreate, session) -> Task:
    """
    Create a new task in the database with error handling.
    
    Args:
        task_data: Task data to create
        session: Database session
        
    Returns:
        Created task object
    """
    try:
        # Create new task
        db_task = Task.model_validate(task_data)
        
        # Add to database
        session.add(db_task)
        await session.commit()
        await session.refresh(db_task)
        
        logger.info(f"Task created successfully with ID: {db_task.id}")
        return db_task
    except IntegrityError as e:
        await session.rollback()
        logger.error(f"Integrity error while creating task: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Task could not be created due to constraint violation"
        )
    except Exception as e:
        await session.rollback()
        logger.error(f"Unexpected error while creating task: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while creating the task"
        )


async def get_task_from_db(task_id: str, user_id: str, session) -> Optional[Task]:
    """
    Retrieve a task from the database by ID and user ID.
    
    Args:
        task_id: ID of the task to retrieve
        user_id: ID of the user who owns the task
        session: Database session
        
    Returns:
        Task object if found, None otherwise
    """
    try:
        # Query for the specific task
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        result = await session.execute(statement)
        task = result.scalar_one_or_none()
        
        if task:
            logger.info(f"Task retrieved successfully with ID: {task.id}")
        else:
            logger.info(f"Task not found with ID: {task_id} for user: {user_id}")
        
        return task
    except Exception as e:
        logger.error(f"Error retrieving task {task_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while retrieving the task"
        )


async def update_task_in_db(task_id: str, user_id: str, task_update: TaskUpdate, session) -> Optional[Task]:
    """
    Update a task in the database.
    
    Args:
        task_id: ID of the task to update
        user_id: ID of the user who owns the task
        task_update: Updated task data
        session: Database session
        
    Returns:
        Updated task object if successful, None if not found
    """
    try:
        # Query for the specific task
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        result = await session.execute(statement)
        task = result.scalar_one_or_none()
        
        if not task:
            logger.info(f"Task not found for update with ID: {task_id} for user: {user_id}")
            return None
        
        # Update the task with new values
        update_data = task_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            if value is not None:
                setattr(task, field, value)
        
        await session.commit()
        await session.refresh(task)
        
        logger.info(f"Task updated successfully with ID: {task.id}")
        return task
    except IntegrityError as e:
        await session.rollback()
        logger.error(f"Integrity error while updating task {task_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Task could not be updated due to constraint violation"
        )
    except Exception as e:
        await session.rollback()
        logger.error(f"Unexpected error while updating task {task_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while updating the task"
        )


async def delete_task_from_db(task_id: str, user_id: str, session) -> bool:
    """
    Delete a task from the database.
    
    Args:
        task_id: ID of the task to delete
        user_id: ID of the user who owns the task
        session: Database session
        
    Returns:
        True if deletion was successful, False if task not found
    """
    try:
        # Query for the specific task
        statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
        result = await session.execute(statement)
        task = result.scalar_one_or_none()
        
        if not task:
            logger.info(f"Task not found for deletion with ID: {task_id} for user: {user_id}")
            return False
        
        # Delete the task
        await session.delete(task)
        await session.commit()
        
        logger.info(f"Task deleted successfully with ID: {task.id}")
        return True
    except Exception as e:
        await session.rollback()
        logger.error(f"Error deleting task {task_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while deleting the task"
        )


async def get_tasks_for_user_from_db(user_id: str, limit: int, offset: int, session) -> list[Task]:
    """
    Retrieve all tasks for a specific user.
    
    Args:
        user_id: ID of the user whose tasks to retrieve
        limit: Maximum number of tasks to return
        offset: Number of tasks to skip
        session: Database session
        
    Returns:
        List of tasks belonging to the user
    """
    try:
        # Query tasks for the authenticated user
        statement = (
            select(Task)
            .where(Task.user_id == user_id)
            .offset(offset)
            .limit(limit)
        )
        results = await session.execute(statement)
        tasks = results.scalars().all()
        
        logger.info(f"Retrieved {len(tasks)} tasks for user: {user_id}")
        return tasks
    except Exception as e:
        logger.error(f"Error retrieving tasks for user {user_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred while retrieving tasks"
        )