from fastapi import APIRouter
from typing import List
from app.db.memory import flags_db

router = APIRouter()

@router.get("/")
def get_flags():
    """
    Get all active flags.
    """
    return sorted(flags_db, key=lambda x: x['created_at'], reverse=True)
