from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime
import uuid

class EventBase(BaseModel):
    agent_id: str
    session_id: str
    event_type: str # tool_call, thought, observation, final_answer
    content: Any
    metadata: Optional[Dict[str, Any]] = {}

class EventCreate(EventBase):
    id: str = str(uuid.uuid4())
    timestamp: datetime = datetime.now()

class Event(EventCreate):
    project_id: str
    risk_score: float = 0.0
