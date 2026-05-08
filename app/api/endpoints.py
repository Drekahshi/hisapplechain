from fastapi import APIRouter, HTTPException
from ..agents.orchestrator import orchestrator
from ..schemas.session import AgentSession

router = APIRouter()

@router.post("/execute")
async def execute_agent_task(agent_key: str, task: str, session: AgentSession):
    context = {
        "member_id": session.member_id,
        "session_id": session.session_id,
        **session.state
    }
    result = await orchestrator.route_task(agent_key, task, context)
    return {"result": result}
