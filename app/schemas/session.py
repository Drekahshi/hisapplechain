from pydantic import BaseModel
from typing import Optional, Dict, Any

class AgentSession(BaseModel):
    session_id: str
    member_id: str
    state: Dict[str, Any] = {}
