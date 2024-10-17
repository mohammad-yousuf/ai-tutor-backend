from fastapi import APIRouter, HTTPException
from .agent_tools import initialize_crew
from .models import AgentInput

router = APIRouter()

@router.post("/run-agent/")
async def run_agent(inputs: AgentInput):
    try:
        crew_manager = initialize_crew()
        result = crew_manager.run(inputs.dict())  # Convert Pydantic model to dict
        return {"result": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))