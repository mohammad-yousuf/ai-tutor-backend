import base64
import io
import json
from typing import Any, Dict, List, Type, TypeVar

import pymupdf
from fastapi import HTTPException, status
from openai import OpenAI
from PIL import Image
from pydantic import BaseModel

from app.course.models import LectureResponse
from app.settings import LLMSettings

T = TypeVar("T", bound=BaseModel)

PROMPT = """\
Please read the content from each page and generate a detailed lecture of approximately 500 words for each page that summarizes and explains the information on each page. Return your response as a JSON array where each element is a string representing the lecture for each page.

The JSON schema for the response should be:

Schema:
{
  "lectures": [
    "string"  # Lecture for page 1
    "string"  # Lecture for page 2
    ...
  ]
}
"""


class LectureService:
    def __init__(self, settings: LLMSettings) -> None:
        self.client = OpenAI(
            api_key=settings.api_key,
            base_url=settings.base_url,
        )
        self.model = settings.model

    def convert_pdf_to_images(self, file_content: bytes):
        pdf_document = pymupdf.open(stream=file_content, filetype="pdf")
        images = []
        for page_number in range(len(pdf_document)):
            page = pdf_document.load_page(page_number)
            pix = page.get_pixmap()
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)  # type: ignore
            images.append(img)

        return images

    def image_to_base64(self, image) -> str:
        buffered = io.BytesIO()
        image.save(buffered, format="PNG")
        img_bytes = buffered.getvalue()
        img_base64 = base64.b64encode(img_bytes).decode("utf-8")
        return img_base64

    def create_gpt_messages(self, base64_images):
        messages = [
            {"role": "system", "content": "You are an assistant that analyzes PDF pages."},
            {"role": "user", "content": PROMPT},
        ]
        for img_base64 in base64_images:
            image_message = {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{img_base64}"},
                    },
                ],
            }
            messages.append(image_message)
        return messages

    def _predict(self, messages: List[Dict[str, str]], response_format: dict | None = None) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,  # type: ignore
            response_format=response_format,  # type: ignore
        )
        res = response.choices[0].message.content
        if res is None:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="AI didnt returned a response"
            )
        return res

    def predict_json_schema(self, prompt: str, schema: Type[T], history: List[Dict[str, Any]]) -> T:
        messages = [{"role": "system", "content": prompt}]
        messages.extend(history)
        response = self._predict(messages, {"type": "json_object"})
        res_dict = json.loads(response)
        res = schema(**res_dict)
        return res

    def get_file_to_lecture(self, file_content: bytes) -> LectureResponse:
        images = self.convert_pdf_to_images(file_content)
        base64_images = [self.image_to_base64(img) for img in images]
        history = self.create_gpt_messages(base64_images)
        lecture_obj = self.predict_json_schema(PROMPT, LectureResponse, history)
        return lecture_obj
