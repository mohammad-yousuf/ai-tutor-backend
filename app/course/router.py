from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.ext.asyncio import AsyncSession

from app.ai.services import TextToSpeechService
from app.course.models import LessonInput
from app.course.schema import Lesson
from app.db import get_session
from app.settings import get_settings

router = APIRouter()


@router.get("/lecture/slide/audio", response_class=FileResponse)
async def create_lecture_audio(input: LessonInput = Depends(), session: AsyncSession = Depends(get_session)):
    lesson = await Lesson.get(session, id=input.lesson_id)
    text = lesson.slides[input.slide_number]
    settings = get_settings().llm
    print(f"Converting text to audio: {text}")
    audio_file_path = TextToSpeechService(settings).convert_to_audio(text)
    return FileResponse(path=audio_file_path, media_type="audio/mpeg", filename="slide_audio.mp3")
