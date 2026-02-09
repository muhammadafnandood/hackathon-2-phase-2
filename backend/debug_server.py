import os
import sys
import logging

# Set up logging to see errors
logging.basicConfig(level=logging.DEBUG)

# Set the environment variable
os.environ["BETTER_AUTH_SECRET"] = "supersecretkeyfordevelopment"
os.environ["DATABASE_URL"] = "sqlite+aiosqlite:///./task_management.db"

# Add the src directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.main import app
import uvicorn

if __name__ == "__main__":
    print("Starting server...")
    try:
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="debug")
    except Exception as e:
        print(f"Error starting server: {e}")
        import traceback
        traceback.print_exc()