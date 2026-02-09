"""Database connection and session management for SQLite (development)."""

from sqlmodel import create_engine, Session
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from typing import AsyncGenerator
import os
from contextlib import asynccontextmanager


# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./task_management.db")


# Create async engine
async_engine = create_async_engine(DATABASE_URL)


# Create async session maker
AsyncSessionLocal = async_sessionmaker(
    bind=async_engine, 
    class_=AsyncSession, 
    expire_on_commit=False
)


async def get_async_session() -> AsyncGenerator[AsyncSession, None]:
    """Get async database session."""
    async with AsyncSessionLocal() as session:
        yield session


async def init_db():
    """Initialize the database and create tables if they don't exist."""
    from models.task_models import User, Task
    from sqlmodel import SQLModel

    async with async_engine.begin() as conn:
        # Create tables
        await conn.run_sync(SQLModel.metadata.create_all)


async def close_db():
    """Close the database engine."""
    await async_engine.dispose()