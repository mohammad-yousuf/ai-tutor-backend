import uuid

import pytest
from fastapi import status
from fastapi.testclient import TestClient

from app.chat.models import MessageResponse, Sender, ThreadResponse
from app.settings import Settings


@pytest.mark.asyncio
async def test_chat_api(test_client: TestClient, settings: Settings):
    thread_id = await _test_create_thread(test_client, lesson_id=settings.test_lesson_id)
    _ = await _test_create_message(test_client, thread_id)


async def _test_create_thread(test_client: TestClient, lesson_id: str) -> uuid.UUID:
    body = {"lesson_id": lesson_id}
    response = test_client.post("/api/chat/thread", json=body)
    assert response.status_code == status.HTTP_200_OK
    assert response.headers["content-type"] == "application/json"

    thread = ThreadResponse(**response.json())
    assert thread.lesson_id
    return thread.id


async def _test_create_message(test_client: TestClient, thread_id: uuid.UUID):
    body = {"thread_id": str(thread_id), "content": "Explain with an example", "sender": Sender.User.value, "time": 30}
    response = test_client.post("/api/chat/message", json=body)
    assert response.status_code == status.HTTP_200_OK
    assert response.headers["content-type"] == "application/json"

    message = MessageResponse(**response.json())
    assert message.sender == Sender.Assistant.value
    assert len(message.content) > 100
