from fastapi import APIRouter
from app.api.v1 import events, agents, flags, rules, projects, auth

api_router = APIRouter()

api_router.include_router(events.router, prefix="/events", tags=["events"])
api_router.include_router(flags.router, prefix="/flags", tags=["flags"])
api_router.include_router(agents.router, prefix="/agents", tags=["agents"])
api_router.include_router(projects.router, prefix="/projects", tags=["projects"])
# api_router.include_router(rules.router, prefix="/rules", tags=["rules"])
# api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
