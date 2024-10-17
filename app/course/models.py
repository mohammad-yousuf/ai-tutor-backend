import uuid
from enum import Enum
from typing import List

from pydantic import BaseModel


class LessonType(Enum):
    YOUTUBE = "youtube"
    POWERPOINT = "powerpoint"


class LessonInput(BaseModel):
    lesson_id: uuid.UUID
    slide_number: int


class LectureResponse(BaseModel):
    slides: List[str]
