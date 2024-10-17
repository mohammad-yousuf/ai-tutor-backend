from __future__ import annotations

from collections.abc import AsyncGenerator

from pydantic import PostgresDsn
from sqlalchemy import NullPool
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from app.settings import get_settings

db_settings = get_settings().database

SQLALCHEMY_DATABASE_URI = str(
    PostgresDsn.build(
        scheme="postgresql+asyncpg",
        username=db_settings.user,
        password=db_settings.password,
        host=db_settings.hostname,
        port=db_settings.port,
        path=db_settings.db,
    )
)

async_engine = create_async_engine(SQLALCHEMY_DATABASE_URI, pool_pre_ping=True, poolclass=NullPool)
async_session = async_sessionmaker(async_engine, expire_on_commit=False)


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with async_session() as session:
        yield session
