from __future__ import annotations

from sqlalchemy import Column, Enum, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.chat.models import Sender
from app.db import Base


class Thread(Base):
    __tablename__ = "threads"

    lesson_id = Column(UUID, ForeignKey("lessons.id"), index=True)
    assistant_thread_id = Column(String)
    messages = relationship("Message", backref="thread", lazy="selectin", order_by="Message.created_at")


class Message(Base):
    __tablename__ = "messages"

    thread_id = Column(UUID, ForeignKey("threads.id"), index=True)
    content = Column(String)
    sender = Column(String, Enum(Sender))
    time = Column(Integer, nullable=True)
    page = Column(Integer, nullable=True)
