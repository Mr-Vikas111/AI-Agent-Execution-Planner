# AI Agents Overview

This document describes all agents available in this repository and their responsibilities.

## Agent Directory

| Agent | File | Domain | Description |
|---|---|---|---|
| Backend Agent | `agents/backend/backend.agent.md` | Backend | FastAPI services, DB models, migrations |
| Frontend Agent | `agents/frontend/frontend.agent.md` | Frontend | React/Next.js components, pages, state |
| Security Agent | `agents/security/security.agent.md` | Security | Vulnerability scanning, auth review |
| Testing Agent | `agents/testing/testing.agent.md` | Testing | Unit, integration, E2E test generation |
| Orchestrator | `agents/orchestration/orchestrator.agent.md` | Orchestration | Decomposes and delegates multi-step tasks |
| Task Decomposer | `agents/orchestration/task-decomposer.agent.md` | Orchestration | Breaks epics into atomic agent tasks |

## Base Behavior
All agents inherit from `agents/shared/base.agent.md`.

## Usage
Agents are invoked by the orchestration engine (`orchestration/engine/orchestrator.py`) or triggered via GitHub Actions (`workflows/ai-agent-run.yml`).
