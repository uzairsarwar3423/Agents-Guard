# Upstash Redis Configuration

We use Upstash for serverless Redis.

## Keys & Patterns

- `queue:events`: List of incoming events waiting for processing.
- `limiter:{api_key}`: Rate limiting counters.
- `agent:state:{session_id}`: Temporary agent memory/state.

## TTL Policies

- Events queue: 24h
- Rate limits: 1m window
