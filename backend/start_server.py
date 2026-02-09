import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

import sys
import os

# Add the src directory to the path so modules can be imported
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.main import app
import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)