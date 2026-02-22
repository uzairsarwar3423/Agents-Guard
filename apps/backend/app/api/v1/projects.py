from fastapi import APIRouter

router = APIRouter()

@router.get("/")
def list_projects():
    return [{"id": "proj_123", "name": "Default Project"}]
