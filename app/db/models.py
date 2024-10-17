import uuid
from datetime import datetime

from pydantic import BaseModel


class CommonModel(BaseModel):
    id: uuid.UUID
    created_at: datetime | None = None
    updated_at: datetime | None = None
