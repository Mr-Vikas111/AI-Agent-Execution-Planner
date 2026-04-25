"""
orchestration/queues/workers.py
Celery task workers for async agent execution.
"""

from __future__ import annotations

import asyncio
import logging
from typing import Any

from .celery_app import app

logger = logging.getLogger(__name__)


@app.task(bind=True, name="orchestration.queues.workers.run_agent_task", max_retries=3)
def run_agent_task(self, task: dict[str, Any], context: dict[str, Any]) -> dict[str, Any]:
    """
    Celery task that runs a single agent task asynchronously.

    Args:
        task: Task dict conforming to TaskGraph node schema.
        context: Accumulated outputs from completed upstream tasks.

    Returns:
        Result dict with task_id and output.
    """
    from orchestration.engine.agent_runner import AgentRunner

    try:
        runner = AgentRunner()
        result = asyncio.run(runner.run_task(task, context))
        logger.info("Task %s completed successfully", task.get("id"))
        return result
    except Exception as exc:
        logger.exception("Task %s failed: %s", task.get("id"), exc)
        raise self.retry(exc=exc, countdown=2 ** self.request.retries) from exc


@app.task(name="orchestration.queues.workers.run_goal")
def run_goal(goal: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
    """
    Celery task that orchestrates a full goal end-to-end.

    Args:
        goal: High-level goal string.
        context: Optional additional context.

    Returns:
        Aggregated results from all tasks.
    """
    from orchestration.engine.orchestrator import Orchestrator

    orchestrator = Orchestrator()
    result = asyncio.run(orchestrator.run(goal, context or {}))
    return result
