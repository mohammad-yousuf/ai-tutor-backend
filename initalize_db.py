import asyncio

from app.ai.services import LLMService
from app.course.models import LectureResponse, LessonType
from app.course.schema import Lesson
from app.db import get_session
from app.settings import get_settings
from app.utils import convert_pdf_to_images


async def generate_default_youtube_lecture(session):
    lesson = await Lesson.create(
        session,
        type=LessonType.YOUTUBE.value,
        url="https://www.youtube.com/watch?v=CYobbeiGgp8",
        assistant_id="asst_VIGL4XYk5cLpDvokAuUoqpdU",
    )
    print(lesson)


PROMPT = """\
Please read the content from each page and generate a detailed lecture of approximately 500 words for each page that summarizes and explains the information on each page. Return your response as a JSON array where each element is a string representing the lecture for each page.

The JSON schema for the response should be:

Schema:
{
  "slides": [
    "string"  # Lecture for page 1
    "string"  # Lecture for page 2
    ...
  ]
}
"""


async def generate_default_slides_lecture(session):
    FILE_PATH = "./test.pdf"
    with open(FILE_PATH, "rb") as file:
        file_content = file.read()
        settings = get_settings().llm
        images = convert_pdf_to_images(file_content)
        lecture = LLMService(settings).predict_json_schema_with_images(PROMPT, LectureResponse, images)

    lesson = await Lesson.create(
        session,
        type=LessonType.POWERPOINT.value,
        url="",
        assistant_id="asst_lZQO7zLfXMGUipy8OgzSneB6",
        slides=lecture.slides,
    )
    print(lesson)


async def main():
    async for session in get_session():
        await generate_default_youtube_lecture(session)
        await generate_default_slides_lecture(session)


if __name__ == "__main__":
    asyncio.run(main())
