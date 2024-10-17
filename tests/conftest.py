import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.settings import Settings, get_settings


@pytest.fixture
def test_client() -> TestClient:
    return TestClient(app)


@pytest.fixture
def settings() -> Settings:
    return get_settings()
