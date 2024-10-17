from typing import List

from sqlalchemy import ARRAY, Column, Enum, String

from app.course.models import LessonType
from app.db import Base


class Lesson(Base):
    __tablename__ = "lessons"

    type = Column(String, Enum(LessonType))
    url: str = Column(String)  # type: ignore
    assistant_id = Column(String)
    slides: List[str] = Column(ARRAY(String))  # type: ignore
