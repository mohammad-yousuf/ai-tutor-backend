import json
from typing import Any, Dict, List, Type, TypeVar

from fastapi import HTTPException, status
from openai import OpenAI
from PIL import Image
from pydantic import BaseModel, ValidationError

from app.settings import LLMSettings
from app.utils import image_to_base64

T = TypeVar("T", bound=BaseModel)


class LLMService:
    def __init__(self, settings: LLMSettings) -> None:
        self.client = OpenAI(
            api_key=settings.api_key,
            base_url=settings.base_url,
        )
        self.model = settings.model

    def predict_json_schema_with_images(self, prompt: str, schema: Type[T], images: List[Image.Image]) -> T:
        image_messages = []
        for image in images:
            image_message = {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {"url": f"data:image/jpeg;base64,{image_to_base64(image)}"},
                    },
                ],
            }
            image_messages.append(image_message)
        return self.predict_json_schema(prompt, schema, image_messages)

    def predict_json_schema(self, prompt: str, schema: Type[T], history: List[Dict[str, Any]], retries: int = 3) -> T:
        messages = [{"role": "system", "content": prompt}]
        messages.extend(history)
        for _ in range(retries):
            response = self._predict(messages, {"type": "json_object"})
            try:
                res_dict = json.loads(response)
                res = schema(**res_dict)
                return res
            except (json.decoder.JSONDecodeError, ValidationError) as e:
                messages.append({"role": "assistant", "content": response})
                messages.append({"role": "system", "content": str(e)})  # type: ignore
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="LLM response invalid")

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
