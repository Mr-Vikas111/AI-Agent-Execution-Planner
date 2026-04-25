# Architecture

## Overview
This repository implements an **AI-native development platform** where specialized agents collaborate to automate software engineering tasks.

## System Diagram

```mermaid
flowchart TD
    Trigger["GitHub Event\n(push / PR / issue)"]
    Workflow["GitHub Actions\nai-agent-run.yml"]
    Orchestrator["Orchestrator\norchestration/engine/orchestrator.py"]
    Planner["Planner\norchestration/engine/planner.py"]
    TaskGraph["Task Graph\norchestration/engine/task_graph.py"]
    Runner["Agent Runner\norchestration/engine/agent_runner.py"]
    Queue["Celery Queue\norchestration/queues/"]
    EventBus["Event Bus\norchestration/events/"]

    BackendAgent["Backend Agent"]
    FrontendAgent["Frontend Agent"]
    SecurityAgent["Security Agent"]
    TestingAgent["Testing Agent"]

    Tools["Tools\n(write_file, run_tests, etc.)"]
    Memory["Memory\n(short_term / long_term / vector)"]

    Trigger --> Workflow --> Orchestrator
    Orchestrator --> Planner --> TaskGraph
    TaskGraph --> Runner --> Queue
    Queue --> BackendAgent & FrontendAgent & SecurityAgent & TestingAgent
    BackendAgent & FrontendAgent & SecurityAgent & TestingAgent --> Tools
    Runner --> EventBus
    Orchestrator <--> Memory
```

## Components

### `.github/agents/`
Declarative agent definitions. Each file describes an agent's domain, responsibilities, and behavior rules.

### `.github/orchestration/`
Python execution engine:
- **orchestrator.py** — entry point; coordinates the full workflow
- **planner.py** — decomposes goals into task graphs via the LLM
- **task_graph.py** — DAG data structure with topological sort
- **agent_runner.py** — dispatches tasks to agents; handles concurrency
- **queues/** — Celery workers for async/distributed execution
- **events/** — async pub/sub event bus for observability

### `.github/tools/`
Executable Python scripts that agents can invoke to take real-world actions (write files, run tests, open PRs).

### `.github/memory/`
Three-tier memory:
- **short_term/** — run-scoped context (in-memory or Redis)
- **long_term/** — persistent facts across runs (DB)
- **vector_store/** — semantic search index over codebase artifacts

### `.github/observability/`
Logging (structured JSON), distributed tracing (OpenTelemetry), and metrics (Prometheus).

## Data Flow
1. A GitHub event triggers `ai-agent-run.yml`
2. The workflow calls `scripts/run_local.py` with the goal
3. The Orchestrator calls the Planner to build a TaskGraph
4. Tasks are dispatched to agents via the AgentRunner (or Celery queue)
5. Each agent reads its instructions, uses tools, and returns output
6. Results are aggregated; the Orchestrator posts a summary and optionally opens a PR
