"""
orchestration/engine/planner.py
Converts a high-level goal into a TaskGraph by calling the
task-decomposer agent.
"""

from __future__ import annotations

import logging
from typing import Any

from .task_graph import TaskGraph

logger = logging.getLogger(__name__)


class Planner:
    """
    Decomposes a natural-language goal into an executable TaskGraph.

    In production, this calls the task-decomposer-agent LLM endpoint.
    The agent returns a JSON task graph conforming to the schema in
    agents/orchestration/task-decomposer.agent.md.
    """

    async def decompose(self, goal: str, context: dict[str, Any]) -> TaskGraph:
        """
        Break a goal into a TaskGraph.

        Args:
            goal: High-level description of what needs to be done.
            context: Additional context (repo state, PR info, etc.).

        Returns:
            A validated TaskGraph ready for execution.
        """
        logger.info("Planner decomposing goal: %s", goal)

        raw_graph = await self._call_decomposer_agent(goal, context)
        graph = TaskGraph.from_dict(raw_graph)

        logger.info("Planner produced %d tasks", len(graph))
        return graph

    async def _call_decomposer_agent(
        self, goal: str, context: dict[str, Any]
    ) -> dict[str, Any]:
        """
        Invoke the task-decomposer agent and return the raw task graph dict.
        Override this method to integrate with your LLM provider.
        """
        raise NotImplementedError(
            "LLM integration not implemented. "
            "Override _call_decomposer_agent() with your provider."
        )
