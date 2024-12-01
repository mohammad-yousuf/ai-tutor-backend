import asyncio
import os
from app.ai.services import LLMService
from app.course.models import LectureResponse, LessonType
from app.course.schema import Lesson
from app.db import get_session
from app.settings import get_settings
from app.utils import convert_pdf_to_images


YOUTUBE_URLS = [
    "https://www.youtube.com/watch?v=CS4cs9xVecg&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=1&pp=iAQB",
    "https://www.youtube.com/watch?v=BYGpKPY9pO0&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=3&pp=iAQB",
    "https://www.youtube.com/watch?v=xflCLdJh0n0&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=4&pp=iAQB",
    "https://www.youtube.com/watch?v=7AZjh2VXD6E&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=6&pp=iAQB",
    "https://www.youtube.com/watch?v=nJyUyKN-XBQ&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=14&pp=iAQB",
    "https://www.youtube.com/watch?v=2BkqApHKwn0&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=20&pp=iAQB",
    "https://www.youtube.com/watch?v=tKcLaGdvabM&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=21&pp=iAQB",
    "https://www.youtube.com/watch?v=V2QlTmh6P2Y&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=22&pp=iAQB",
    "https://www.youtube.com/watch?v=0S9c7nHoDws&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=23&pp=iAQB",
    "https://www.youtube.com/watch?v=k_S5fnKjO-4&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=24&pp=iAQB",
    "https://www.youtube.com/watch?v=fXOsFF95ifk&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=25&pp=iAQB",
    "https://www.youtube.com/watch?v=rMOdrD61IoU&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=27&pp=iAQB",
    "https://www.youtube.com/watch?v=xy5MOQpx3aQ&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=28&pp=iAQB",
    "https://www.youtube.com/watch?v=kkWRbIb42Ms&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=29&pp=iAQB",
    "https://www.youtube.com/watch?v=Xvg00QnyaIY&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=30&pp=iAQB",
    "https://www.youtube.com/watch?v=NkOv_k7r6no&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=31&pp=iAQB",
    "https://www.youtube.com/watch?v=P7_jFxTtJEo&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=32&pp=iAQB",
    "https://www.youtube.com/watch?v=7bLEWDZng_M&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=33&pp=iAQB",
    "https://www.youtube.com/watch?v=yXcQ4B-YSjQ&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=34&pp=iAQB",
    "https://www.youtube.com/watch?v=6by6Xas_Kho&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=35&pp=iAQB",
    "https://www.youtube.com/watch?v=2gw5tE2ziqA&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=36&pp=iAQB",
    "https://www.youtube.com/watch?v=a8i2eJin0lY&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=37&pp=iAQB",
    "https://www.youtube.com/watch?v=yslMo3hSbqE&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=38&pp=iAQB",
    "https://www.youtube.com/watch?v=5dWp1mw_XNk&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=40",
    "https://www.youtube.com/watch?v=B7-iPbddhsw&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=41",
    "https://www.youtube.com/watch?v=qzPQ8cEsVK8&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=42",
    "https://www.youtube.com/watch?v=VTE2KlfoO3Q&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=43",
    "https://www.youtube.com/watch?v=2zgon7XfN4I&list=PLkDaE6sCZn6Ec-XTbcX1uRg2_u4xOEky0&index=44",
]


async def generate_default_youtube_lectures(session):
    # Create lessons for each YouTube URL and store the lesson ID
    for url in YOUTUBE_URLS:
        lesson = await Lesson.create(
            session,
            type=LessonType.YOUTUBE.value,
            url=url,
            assistant_id="asst_VIGL4XYk5cLpDvokAuUoqpdU",
        )
        print(f"Created lesson with ID {lesson.id} for URL {url}")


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


async def generate_default_slides_lectures(session):
    folder_path = "./js-course"
    settings = get_settings().llm

    for file_name in os.listdir(folder_path):
        if file_name.endswith(".pdf"):
            file_path = os.path.join(folder_path, file_name)
            print(f"Processing {file_name}...")

            with open(file_path, "rb") as file:
                file_content = file.read()
                images = convert_pdf_to_images(file_content)  # Assuming this function converts PDF pages to images
                lecture = LLMService(settings).predict_json_schema_with_images(
                    PROMPT,
                    LectureResponse,
                    images,
                )

            lesson = await Lesson.create(
                session,
                type=LessonType.POWERPOINT.value,
                url="",
                assistant_id="asst_lZQO7zLfXMGUipy8OgzSneB6",
                slides=lecture.slides,
            )
            print(f"Created lesson for {file_name} with ID {lesson.id}")


async def main():
    async for session in get_session():
        await generate_default_youtube_lectures(session)
        await generate_default_slides_lectures(session)


if __name__ == "__main__":
    asyncio.run(main())