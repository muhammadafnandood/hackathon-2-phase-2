import asyncio
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Add the src directory to the path so modules can be imported
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from src.api.auth_api import login, LoginRequest
from src.database.session import get_async_session
from sqlmodel.ext.asyncio.session import AsyncSession

async def test_login():
    # Create a login request
    login_req = LoginRequest(email="test@example.com", password="test123")
    
    async for session in get_async_session():
        try:
            # Try to call the login function directly
            result = await login(login_req, session)
            print("Login successful:", result)
            break
        except Exception as e:
            print(f"Error during login: {e}")
            import traceback
            traceback.print_exc()
            break

if __name__ == "__main__":
    asyncio.run(test_login())