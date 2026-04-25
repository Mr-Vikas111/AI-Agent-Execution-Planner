"""
orchestration/events/event_bus.py
Simple async event bus for publishing and subscribing to orchestration events.
"""

from __future__ import annotations

import asyncio
import logging
from collections import defaultdict
from typing import Any, Awaitable, Callable

logger = logging.getLogger(__name__)

Handler = Callable[[dict[str, Any]], Awaitable[None]]


class EventBus:
    """
    In-process async pub/sub event bus.

    Usage:
        bus = EventBus()

        @bus.subscribe("task.completed")
        async def on_task_completed(event: dict) -> None:
            print(event)

        await bus.publish("task.completed", {"task_id": "task-1", "output": ...})
    """

    def __init__(self) -> None:
        self._handlers: dict[str, list[Handler]] = defaultdict(list)

    def subscribe(self, event_type: str) -> Callable[[Handler], Handler]:
        """Decorator to register a handler for an event type."""

        def decorator(fn: Handler) -> Handler:
            self._handlers[event_type].append(fn)
            logger.debug("Subscribed %s to %s", fn.__name__, event_type)
            return fn

        return decorator

    async def publish(self, event_type: str, payload: dict[str, Any]) -> None:
        """
        Publish an event to all registered handlers.

        Args:
            event_type: Event name string (e.g., 'task.completed').
            payload: Event data dict.
        """
        handlers = self._handlers.get(event_type, [])
        if not handlers:
            logger.debug("No handlers for event: %s", event_type)
            return

        logger.debug("Publishing %s to %d handler(s)", event_type, len(handlers))
        await asyncio.gather(*(h(payload) for h in handlers))


# Singleton instance
bus = EventBus()
