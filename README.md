# AgentGuards 🛡️

**Comprehensive Observability & Security Platform for AI Agents**

## 📂 Structure

- **apps/backend** (`:8000`): FastAPI Audit Engine & Event Ingestion.
- **apps/frontend** (`:3000`): Next.js Dashboard.
- **packages/sdk-python**: Python SDK for AI agents.
- **infra**: Orchestration & Configs.

## 🚀 Quick Start (Local Demo)

Follow these steps to see the Audit Engine in action.

### 1. Start External Services (DB & Redis)
```bash
docker-compose up -d db redis
```
*(If you don't have Docker, the backend currently mocks the DB in memory for demo purposes, so this is optional for the MVP run!)*

### 2. Run the Backend
```bash
cd apps/backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### 3. Run the Frontend
```bash
cd apps/frontend
npm run dev
```
Open [http://localhost:3000/dashboard](http://localhost:3000/dashboard).

### 4. Simulate Agent Traffic
Open a new terminal and run:
```bash
python scripts/simulate_traffic.py
```
**Watch the Backend logs!** You will see "🚨 CRITICAL: Destructive command detected!" when the script tries to run `rm -rf`.

## 🧠 Features Implemented

- **Real-time Event Ingestion**: `/api/v1/events` endpoint.
- **Heuristic Audit Engine**: Detects `rm -rf`, secrets, and repetitive loops.
- **Live Dashboard**: Visualizes events, risk scores, and flags.
- **Flag System**: Automatically creates flags for risky behavior.
