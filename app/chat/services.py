from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.ai.services import AssistantService, YoutubeTranscriptService
from app.chat.models import MessageBase, MessageRequest
from app.chat.schema import Thread, Message
from app.course import Lesson, LessonType
from app.settings import LLMSettings
from fastapi.responses import StreamingResponse
from sqlalchemy.ext.asyncio import AsyncSession
from app.chat.models import MessageRequest
from app.settings import LLMSettings
import asyncio
from typing import AsyncGenerator

async def ask_assistant(session: AsyncSession, message: MessageRequest, llm_settings: LLMSettings) -> StreamingResponse:

    thread = await Thread.get(session, id=message.thread_id)
    assistant_thread_id = str(thread.assistant_thread_id)
    lesson = await Lesson.get(session, id=thread.lesson_id)

    assistant_service = AssistantService(llm_settings)
    
    if lesson.type == LessonType.YOUTUBE.value:
        video_transcript = YoutubeTranscriptService().get_transcript(lesson.url, time=message.time)
        return await stream_and_store_response(session, assistant_service, assistant_thread_id, video_transcript, message)
    elif lesson.type == LessonType.POWERPOINT.value and message.page:
        slide = lesson.slides[message.page]
        return await stream_and_store_response(session, assistant_service, assistant_thread_id, slide, message)
    
    raise HTTPException(status.HTTP_400_BAD_REQUEST, "Invalid Lesson Type or Items missing from request")

async def stream_and_store_response(
    session: AsyncSession, assistant_service: AssistantService, thread_id: str, content: str, message: MessageRequest
) -> StreamingResponse:
    accumulated_response = []
    store_task = None

    async def response_generator() -> AsyncGenerator[str, None]:
        nonlocal store_task
        async for chunk in assistant_service.stream_response(thread_id, content, message):
            accumulated_response.append(chunk)
            yield chunk
        
        # Create the task to store the response asynchronously
        store_task = asyncio.create_task(store_response_in_db(session, accumulated_response, message))

    response = StreamingResponse(response_generator(), media_type="text/plain")

    # Ensure the store task is awaited once the response is done
    async def finalize_store_task():
        if store_task:
            await store_task

    response.background = finalize_store_task  # Attach finalization to the response

    return response

async def store_response_in_db(session: AsyncSession, accumulated_response: list, message: MessageRequest):

    full_response = "".join(accumulated_response).strip()
    ai_message = MessageBase(thread_id=message.thread_id, content=full_response, sender="assistant")
    await Message.create(session, **ai_message.model_dump())
    await session.commit()