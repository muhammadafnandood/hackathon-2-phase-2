"""Database models for the task management application."""

from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime
import uuid

if TYPE_CHECKING:
    pass


def generate_uuid():
    """Generate a UUID string."""
    return str(uuid.uuid4())


class UserBase(SQLModel):
    """Base model for User with common fields."""
    email: str = Field(unique=True, nullable=False)
    name: Optional[str] = Field(default=None)


class User(UserBase, table=True):
    """User model representing an application user."""
    id: str = Field(default_factory=generate_uuid, primary_key=True, nullable=False)
    hashed_password: str = Field(nullable=False)

    # Relationship to tasks
    tasks: list["Task"] = Relationship(back_populates="user")


class UserRead(UserBase):
    """Schema for reading user data."""
    id: str


class UserCreate(UserBase):
    """Schema for creating a new user."""
    password: str


class UserUpdate(SQLModel):
    """Schema for updating user data."""
    email: Optional[str] = None
    name: Optional[str] = None


class TaskBase(SQLModel):
    """Base model for Task with common fields."""
    title: str = Field(nullable=False, max_length=255)
    description: Optional[str] = Field(default=None)
    completed: bool = Field(default=False)
    user_id: str = Field(foreign_key="user.id", nullable=False)


class Task(TaskBase, table=True):
    """Task model representing a user's task."""
    id: str = Field(default_factory=generate_uuid, primary_key=True, nullable=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow, sa_column_kwargs={"onupdate": datetime.utcnow})
    
    # Relationship to user
    user: User = Relationship(back_populates="tasks")


class TaskRead(TaskBase):
    """Schema for reading task data."""
    id: str
    created_at: datetime
    updated_at: datetime


class TaskCreate(TaskBase):
    """Schema for creating a new task."""
    title: str  # Required field
    user_id: str  # Required field


class TaskUpdate(SQLModel):
    """Schema for updating task data."""
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None