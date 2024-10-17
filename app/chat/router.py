from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.ai.services import AssistantService
from app.chat.models import MessageRequest, MessageResponse, ThreadRequest, ThreadResponse
from app.chat.schema import Message, Thread
from app.chat.services import ask_assistant
from app.db import get_session
from app.settings import Settings, get_settings

router = APIRouter()


@router.post("/thread", response_model=ThreadResponse)
async def create_thread(
    thread: ThreadRequest, session: AsyncSession = Depends(get_session), settings: Settings = Depends(get_settings)
):
    thread_id = await AssistantService(settings.llm).create_thread()  # Add await here
    thread_db = await Thread.create(session, **thread.model_dump(), assistant_thread_id=thread_id)
    return ThreadResponse(**thread_db.__dict__)


@router.post("/message", response_model=MessageResponse)
async def add_message(
    message: MessageRequest, session: AsyncSession = Depends(get_session), settings: Settings = Depends(get_settings)
):
    _ = await Message.create(session, **message.model_dump())
    return await ask_assistant(session, message, settings.llm)
