from __future__ import annotations

import os
from functools import lru_cache

import yaml
from pydantic import BaseModel


@lru_cache
def get_settings() -> Settings:
    config = yaml.safe_load(open("config.yaml", "r"))
    env = os.getenv("ENV")
    default_data = config.get("default", {})
    default_data = default_data if default_data is not None else {}
    env_data = config.get(env, {})
    env_data = env_data if env_data is not None else {}
    return Settings(**{**default_data, **env_data})


class DatabaseSettings(BaseModel):
    hostname: str
    user: str
    password: str
    port: int
    db: str


class LLMSettings(BaseModel):
    base_url: str
    model: str
    api_key: str


class Settings(BaseModel):
    database: DatabaseSettings
    llm: LLMSettings
    test_lesson_id: str
