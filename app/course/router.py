from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.ai.services import TextToSpeechService
from app.course.models import LessonInput, LessonType
from app.course.schema import Lesson
from app.db import get_session
from app.settings import get_settings
from sqlalchemy.future import select

router = APIRouter()


@router.get("/lecture/slide/audio", response_class=FileResponse)
async def create_lecture_audio(input: LessonInput = Depends(), session: AsyncSession = Depends(get_session)):
    lesson = await Lesson.get(session, id=input.lesson_id)
    text = lesson.slides[input.slide_number]
    settings = get_settings().llm
    print(f"Converting text to audio: {text}")
    audio_file_path = TextToSpeechService(settings).convert_to_audio(text)
    return FileResponse(path=audio_file_path, media_type="audio/mpeg", filename="slide_audio.mp3")




@router.get("/youtube-lessons")
async def get_youtube_lessons(session: AsyncSession = Depends(get_session)):
    # Create a select statement for lessons of type "YOUTUBE"
    stmt = select(Lesson).where(Lesson.type == LessonType.YOUTUBE.value)
    
    # Execute the select statement asynchronously
    result = await session.execute(stmt)
    
    # Extract the lessons from the result
    youtube_lessons = result.scalars().all()
    
    # Extract and return the lesson IDs
    lesson_ids = [lesson.id for lesson in youtube_lessons]
    
    return {"lesson_ids": lesson_ids}



