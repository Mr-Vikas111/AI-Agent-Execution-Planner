# Long-Term Memory

Stores persistent facts about the codebase, decisions, and learned patterns
across orchestration runs.

## Schema
Each entry is a JSON file named `<topic>.json`:

```json
{
  "topic": "auth-patterns",
  "facts": [
    {
      "fact": "JWT tokens are stored in HttpOnly cookies",
      "source": "run-abc123",
      "created_at": "ISO8601"
    }
  ]
}
```

## Lifecycle
- Written when an agent makes a significant architectural decision
- Read at the start of each run to seed agent context
- Reviewed and pruned periodically by the orchestrator

## Rules
- Never store secrets, credentials, or PII
- Keep facts concise — one atomic fact per entry
