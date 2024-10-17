from fastapi import APIRouter

from app.auth import router as auth_router
from app.chat import router as chat_router
from app.course import router as course_router
from app.agents.agent_router import router as agent_router  # Import the agent router

api_router = APIRouter()
api_router.include_router(auth_router, prefix="/user", tags=["auth"])
api_router.include_router(chat_router, prefix="/chat", tags=["chat"])
api_router.include_router(course_router, prefix="/course", tags=["course"])
api_router.include_router(agent_router, prefix="/agent", tags=["agent"])  # Include the agent router
