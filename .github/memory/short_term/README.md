# Short-Term Memory

Stores transient context scoped to a single orchestration run.

## Schema
Each entry is a JSON file named `<run_id>.json`:

```json
{
  "run_id": "uuid",
  "goal": "...",
  "started_at": "ISO8601",
  "tasks": {
    "task-1": { "status": "completed", "output": "..." }
  }
}
```

## Lifecycle
- Created when a new orchestration run starts
- Deleted or archived on run completion
- Never stored beyond the current session
