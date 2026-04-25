"""
orchestration/engine/orchestrator.py
Top-level orchestrator: receives a goal, builds a task graph,
dispatches tasks to agents, and assembles the final result.
"""

from __future__ import annotations

import logging
from typing import Any

from .agent_runner import AgentRunner
from .planner import Planner
from .task_graph import TaskGraph

logger = logging.getLogger(__name__)


class Orchestrator:
    """
    Coordinates the end-to-end execution of a multi-agent workflow.

    Usage:
        orchestrator = Orchestrator()
        result = await orchestrator.run("Add a user authentication system")
    """

    def __init__(self) -> None:
        self.planner = Planner()
        self.runner = AgentRunner()

    async def run(self, goal: str, context: dict[str, Any] | None = None) -> dict[str, Any]:
        """
        Execute a high-level goal end-to-end.

        Args:
            goal: Natural language description of the desired outcome.
            context: Optional additional context (e.g., repo state, PR info).

        Returns:
            Aggregated results from all executed tasks.
        """
        logger.info("Orchestrator starting goal: %s", goal)

        # 1. Decompose the goal into a task graph
        task_graph: TaskGraph = await self.planner.decompose(goal, context or {})
        logger.info("Task graph built: %d tasks", len(task_graph))

        results: dict[str, Any] = {}

        # 2. Execute tasks respecting dependency order
        for batch in task_graph.execution_batches():
            batch_results = await self.runner.run_batch(batch, context=results)
            results.update(batch_results)

        logger.info("Orchestrator completed goal: %s", goal)
        return results
