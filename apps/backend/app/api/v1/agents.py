from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_agents():
    return [{"id": "agent_abc", "name": "Support Bot"}]
