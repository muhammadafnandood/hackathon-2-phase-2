import asyncio
import sys
import os

# Add the src directory to the path so modules can be imported
sys.path.insert(0, os.path.join(os.path.dirname(__file__)))

from api.auth_api import signup, SignupRequest
from database.session import get_async_session, init_db
from sqlmodel.ext.asyncio.session import AsyncSession

async def test_signup():
    # Initialize the database
    await init_db()
    
    # Create a mock session
    async for session in get_async_session():
        # Create a signup request
        signup_req = SignupRequest(email="test@example.com", password="test123")
        
        try:
            # Try to call the signup function directly
            result = await signup(signup_req, session)
            print("Signup successful:", result)
            break
        except Exception as e:
            print(f"Error during signup: {e}")
            import traceback
            traceback.print_exc()
            break

if __name__ == "__main__":
    asyncio.run(test_signup())