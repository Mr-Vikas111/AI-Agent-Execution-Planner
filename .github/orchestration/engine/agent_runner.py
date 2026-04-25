"""
orchestration/engine/agent_runner.py
Loads agent configs and dispatches tasks to the correct agent.
"""

from __future__ import annotations

import asyncio
import logging
from typing import Any

logger = logging.getLogger(__name__)

# Registry mapping agent names to their config paths
AGENT_REGISTRY: dict[str, str] = {
    "backend-agent": "agents/backend/backend.agent.md",
    "frontend-agent": "agents/frontend/frontend.agent.md",
    "security-agent": "agents/security/security.agent.md",
    "testing-agent": "agents/testing/testing.agent.md",
    "orchestrator-agent": "agents/orchestration/orchestrator.agent.md",
}


class AgentRunner:
    """Dispatches individual tasks to the appropriate agent."""

    async def run_task(self, task: dict[str, Any], context: dict[str, Any]) -> dict[str, Any]:
        """
        Execute a single task using the designated agent.

        Args:
            task: Task dict with at minimum 'id', 'agent', 'title', 'inputs'.
            context: Accumulated results from previously completed tasks.

        Returns:
            Dict with 'task_id' and 'output'.
        """
        agent_name = task.get("agent")
        if agent_name not in AGENT_REGISTRY:
            raise ValueError(f"Unknown agent: {agent_name!r}")

        logger.info("Running task %s with agent %s", task["id"], agent_name)

        # TODO: Replace with actual LLM / agent invocation
        output = await self._invoke_agent(agent_name, task, context)

        return {"task_id": task["id"], "output": output}

    async def run_batch(
        self,
        tasks: list[dict[str, Any]],
        context: dict[str, Any],
    ) -> dict[str, Any]:
        """
        Execute a batch of independent tasks concurrently.

        Returns:
            Dict mapping task_id -> output for all tasks in the batch.
        """
        coros = [self.run_task(task, context) for task in tasks]
        results = await asyncio.gather(*coros)
        return {r["task_id"]: r["output"] for r in results}

    async def _invoke_agent(
        self,
        agent_name: str,
        task: dict[str, Any],
        context: dict[str, Any],
    ) -> Any:
        """Stub for LLM/agent invocation. Override in production."""
        raise NotImplementedError(
            f"Agent invocation not implemented for {agent_name!r}. "
            "Integrate with your LLM provider here."
        )
