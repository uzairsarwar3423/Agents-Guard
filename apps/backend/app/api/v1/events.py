from fastapi import APIRouter, BackgroundTasks
from typing import List
from app.schemas.event import EventCreate, Event
from app.services.audit_engine import AuditEngine
from app.db.memory import events_db

router = APIRouter()

@router.post("/", response_model=dict)
async def ingest_event(
    event_in: EventCreate,
    background_tasks: BackgroundTasks
):
    """
    Ingest an event from an agent.
    """
    # Create full event object
    event = Event(**event_in.dict(), project_id="default")
    
    # Store in memory (MVP)
    events_db.append(event)
    
    # Trigger analysis
    background_tasks.add_task(AuditEngine.analyze_event, event)
    
    return {"status": "received", "id": event.id}

@router.get("/", response_model=List[Event])
def get_events(limit: int = 50):
    """
    Get recent events.
    """
    # Sort by timestamp desc
    return sorted(events_db, key=lambda x: x.timestamp, reverse=True)[:limit]
