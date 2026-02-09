"""Database migration script for task management application."""

import asyncio
from sqlmodel import SQLModel
from sqlalchemy.engine import create_engine
import os
from src.models.task_models import User, Task


# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql+asyncpg://user:password@localhost/dbname")
# For migrations, we need to use the sync version
SYNC_DATABASE_URL = DATABASE_URL.replace("+asyncpg", "")


def run_migrations():
    """Run database migrations to create tables."""
    # Create sync engine
    engine = create_engine(SYNC_DATABASE_URL)
    
    # Create all tables
    SQLModel.metadata.create_all(engine)
    
    print("Database migrations completed successfully!")


if __name__ == "__main__":
    run_migrations()