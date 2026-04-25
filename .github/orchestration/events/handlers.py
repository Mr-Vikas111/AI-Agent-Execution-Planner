"""
orchestration/events/handlers.py
Default event handlers wired to the orchestration event bus.
"""

from __future__ import annotations

import logging
from typing import Any

from .event_bus import bus

logger = logging.getLogger(__name__)


@bus.subscribe("task.started")
async def on_task_started(event: dict[str, Any]) -> None:
    logger.info("[EVENT] task.started — id=%s agent=%s", event.get("task_id"), event.get("agent"))


@bus.subscribe("task.completed")
async def on_task_completed(event: dict[str, Any]) -> None:
    logger.info("[EVENT] task.completed — id=%s", event.get("task_id"))


@bus.subscribe("task.failed")
async def on_task_failed(event: dict[str, Any]) -> None:
    logger.error(
        "[EVENT] task.failed — id=%s error=%s",
        event.get("task_id"),
        event.get("error"),
    )


@bus.subscribe("goal.completed")
async def on_goal_completed(event: dict[str, Any]) -> None:
    logger.info("[EVENT] goal.completed — goal=%r tasks=%d", event.get("goal"), event.get("task_count", 0))


@bus.subscribe("goal.failed")
async def on_goal_failed(event: dict[str, Any]) -> None:
    logger.error("[EVENT] goal.failed — goal=%r error=%s", event.get("goal"), event.get("error"))
