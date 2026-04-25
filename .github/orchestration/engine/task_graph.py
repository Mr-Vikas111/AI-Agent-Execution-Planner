"""
orchestration/engine/task_graph.py
Represents a directed acyclic graph (DAG) of agent tasks.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Iterator


@dataclass
class Task:
    id: str
    title: str
    agent: str
    depends_on: list[str] = field(default_factory=list)
    inputs: list[str] = field(default_factory=list)
    outputs: list[str] = field(default_factory=list)
    priority: int = 0
    metadata: dict[str, Any] = field(default_factory=dict)


class TaskGraph:
    """
    A DAG of Tasks. Provides topological-sort-based execution batches
    so independent tasks can run concurrently.
    """

    def __init__(self, tasks: list[Task]) -> None:
        self._tasks: dict[str, Task] = {t.id: t for t in tasks}
        self._validate()

    def __len__(self) -> int:
        return len(self._tasks)

    def _validate(self) -> None:
        for task in self._tasks.values():
            for dep in task.depends_on:
                if dep not in self._tasks:
                    raise ValueError(
                        f"Task {task.id!r} depends on unknown task {dep!r}"
                    )

    def execution_batches(self) -> Iterator[list[Task]]:
        """
        Yield batches of tasks that can be executed concurrently.
        Uses Kahn's algorithm for topological sort.
        """
        in_degree: dict[str, int] = {tid: 0 for tid in self._tasks}
        for task in self._tasks.values():
            for dep in task.depends_on:
                in_degree[task.id] += 1

        ready = [t for tid, t in self._tasks.items() if in_degree[tid] == 0]
        completed: set[str] = set()

        while ready:
            # Sort by priority (higher number = higher priority)
            batch = sorted(ready, key=lambda t: -t.priority)
            yield batch

            completed.update(t.id for t in batch)
            ready = []

            for task in self._tasks.values():
                if task.id in completed:
                    continue
                if all(dep in completed for dep in task.depends_on):
                    ready.append(task)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "TaskGraph":
        tasks = [Task(**t) for t in data.get("tasks", [])]
        return cls(tasks)
