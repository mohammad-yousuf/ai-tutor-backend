from pydantic import BaseModel

class AgentInput(BaseModel):
    topic: str
