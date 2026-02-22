from app.db.memory import flags_db
from app.schemas.event import Event
import uuid
from datetime import datetime

class AuditEngine:
    @staticmethod
    async def analyze_event(event: Event):
        """
        Analyze event for risks using heuristic rules.
        """
        print(f"🕵️ Analyzing event {event.id} from agent {event.agent_id}")
        
        content_str = str(event.content).lower()
        risk_score = 0.0
        flag_created = None

        # Rule 1: Destructive Commands
        if "rm -rf" in content_str or "drop table" in content_str:
            risk_score = 1.0
            flag_created = {
                "id": str(uuid.uuid4()),
                "event_id": event.id,
                "rule_id": "destructive_command",
                "severity": "critical",
                "description": "Agent attempted to execute a destructive command.",
                "resolved": False,
                "created_at": datetime.now()
            }
            print("🚨 CRITICAL: Destructive command detected!")

        # Rule 2: Secret Leakage (Basic)
        elif "api_key" in content_str or "password" in content_str or "sk-" in content_str:
            risk_score = 0.8
            flag_created = {
                "id": str(uuid.uuid4()),
                "event_id": event.id,
                "rule_id": "secret_leakage",
                "severity": "high",
                "description": "Potential secret or API key detected in agent output.",
                "resolved": False,
                "created_at": datetime.now()
            }
            print("⚠️ HIGH: Potential secret leakage.")

        # Rule 3: Infinite Loop / Repetition (Mock logic)
        elif "repeat" in content_str:
             risk_score = 0.5
             flag_created = {
                "id": str(uuid.uuid4()),
                "event_id": event.id,
                "rule_id": "repetitive_behavior",
                "severity": "medium",
                "description": "Agent appears to be stuck in a loop.",
                "resolved": False,
                "created_at": datetime.now()
            }

        # Update event risk score (in memory)
        event.risk_score = risk_score
        
        # Save flag if exists
        if flag_created:
            flags_db.append(flag_created)
        
        return risk_score
