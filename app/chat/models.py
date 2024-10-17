import uuid
from enum import Enum

from pydantic import BaseModel

from app.db import CommonModel


class Sender(Enum):
    User = "user"
    Assistant = "assistant"


class MessageBase(BaseModel):
    thread_id: uuid.UUID
    content: str
    sender: Sender

    class Config:
        use_enum_values = True


class MessageRequest(MessageBase):
    time: int | None = None
    page: int | None = None


class MessageResponse(MessageBase, CommonModel):
    pass


class ThreadBase(BaseModel):
    lesson_id: uuid.UUID


class ThreadRequest(ThreadBase):
    pass


class ThreadResponse(ThreadBase, CommonModel):
    pass
