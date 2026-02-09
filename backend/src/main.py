"""Main application entry point for the task management backend."""

import os
import sys
import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Add the src directory to the path so modules can be imported
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from api.task_api import router as task_router
from api.auth_api import router as auth_router
from database.session import init_db, close_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for initialization and cleanup."""
    # Startup
    print("Initializing database...")
    await init_db()
    print("Database initialized.")

    yield  # Application runs here

    # Shutdown
    print("Closing database connections...")
    await close_db()
    print("Database connections closed.")


# Create the FastAPI app with lifespan
app = FastAPI(
    title="Task Management API",
    version="1.0.0",
    description="Secure, multi-user task management API with JWT authentication",
    lifespan=lifespan
)

# Add CORS middleware (adjust origins as needed for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth_router)
app.include_router(task_router)


@app.get("/")
def read_root():
    """Root endpoint for health check."""
    return {"status": "ok", "message": "Task Management API is running"}


@app.get("/health")
def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "task-management-api"}


if __name__ == "__main__":
    # Get host and port from environment or use defaults
    host = os.getenv("HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8000"))

    # Run the application
    uvicorn.run("main:app", host=host, port=port, reload=True)