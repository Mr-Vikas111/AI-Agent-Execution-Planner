# Agent Design

## Philosophy
Agents are **declarative** (`.agent.md` files) paired with **imperative** execution (Python engine). The split keeps agent behavior readable and auditable while the engine handles concurrency, retries, and observability.

## Agent Anatomy

```
agents/<domain>/
├── <name>.agent.md   # declarative: role, rules, I/O contracts
├── config.yaml        # runtime: model, timeouts, context files
└── tools.yaml         # security: allowed/denied tools
```

### `*.agent.md`
- YAML frontmatter: `name`, `description`, `version`, `base`
- Markdown body: responsibilities, behavior rules, output format

### `config.yaml`
Controls the LLM call parameters and which instruction files to inject.

### `tools.yaml`
Allowlist/denylist of tools from `.github/tools/`. Enforced by the `AgentRunner` before dispatching.

## Inheritance
All agents inherit from `agents/shared/base.agent.md` which defines universal rules (code quality, security, communication, tool use, memory).

## Task Contract
Every task passed to an agent has:
```json
{
  "id": "task-1",
  "title": "...",
  "agent": "backend-agent",
  "depends_on": [],
  "inputs": ["path/to/context"],
  "outputs": ["path/to/expected/output"]
}
```

Agents return:
```json
{
  "task_id": "task-1",
  "output": { ... }
}
```

## Adding a New Agent

1. Create `agents/<domain>/<name>.agent.md` — define role and rules
2. Create `agents/<domain>/config.yaml` — set model and context
3. Create `agents/<domain>/tools.yaml` — restrict tool access
4. Register the agent in `configs/agents.yaml`
5. Update the delegation map in `agents/orchestration/orchestrator.agent.md`
6. Add the agent to `AGENTS.md`
