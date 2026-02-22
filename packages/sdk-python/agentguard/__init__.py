import requests
import uuid
from datetime import datetime
from typing import Any, Dict, Optional
import os

class AgentGuard:
    def __init__(self, api_key: str = None, api_url: str = "http://localhost:8000/api/v1"):
        self.api_key = api_key or os.getenv("AGENTGUARD_API_KEY")
        self.api_url = api_url
        self.session_id = str(uuid.uuid4())
        
    def log(self, 
            event_type: str, 
            content: Any, 
            agent_id: str = "default", 
            metadata: Dict = None):
        """
        Log an event to AgentGuards.
        """
        payload = {
            "agent_id": agent_id,
            "session_id": self.session_id,
            "event_type": event_type,
            "content": content,
            "metadata": metadata or {},
            "timestamp": datetime.now().isoformat()
        }
        
        try:
            # TODO: Add Authorization header
            res = requests.post(f"{self.api_url}/events/", json=payload, timeout=2)
            return res.json()
        except Exception as e:
            # Silent fail to not break agent flow
            print(f"[AgentGuard] Error logging event: {e}")
            return None

# Global instance
_client = None

def init(api_key: str = None, api_url: str = None):
    global _client
    _client = AgentGuard(api_key, api_url)
    return _client

def log_audit(action, content, **kwargs):
    if not _client:
        print("[AgentGuard] Not initialized.")
        return
    return _client.log(action, content, **kwargs)
