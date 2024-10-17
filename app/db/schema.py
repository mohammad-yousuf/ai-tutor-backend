from __future__ import annotations

import uuid
from datetime import datetime
from typing import Type, TypeVar

from fastapi import HTTPException, status
from sqlalchemy import Column, DateTime, delete, select
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import DeclarativeBase

T = TypeVar("T", bound="Base")


class Base(DeclarativeBase):

    id = Column(UUID, primary_key=True, default=lambda _: str(uuid.uuid4()))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    @classmethod
    async def create(cls: Type[T], session: AsyncSession, **kwargs) -> T:
        model = cls(**kwargs)
        session.add(model)
        await session.commit()
        return model

    @classmethod
    async def get(cls: Type[T], session: AsyncSession, **kwargs) -> T:
        model = await cls.get_optional(session, **kwargs)
        if model is None:
            raise HTTPException(status.HTTP_404_NOT_FOUND, f"{cls.__tablename__} not found")
        return model

    @classmethod
    async def get_optional(cls: Type[T], session: AsyncSession, **kwargs) -> T | None:
        query = select(cls)
        for key, value in kwargs.items():
            query = query.where(getattr(cls, key) == value)
        model = (await session.execute(query)).scalar_one_or_none()
        return model

    @classmethod
    async def update(cls, id: uuid.UUID, session: AsyncSession, **kwargs):
        model = await cls.get(session, id=id)
        for key, value in kwargs.items():
            if value is not None and hasattr(model, key):
                setattr(model, key, value)
        await session.commit()
        return model

    @classmethod
    async def delete(cls: Type[T], session: AsyncSession, **kwargs):
        query = delete(cls)
        for key, value in kwargs.items():
            query = query.where(getattr(cls, key) == value)
        await session.execute(query)
        await session.commit()
