"""
tests/orchestration/test_task_graph.py
Unit tests for the TaskGraph class.
"""

import pytest

from orchestration.engine.task_graph import Task, TaskGraph


def make_task(id: str, depends_on: list[str] | None = None, priority: int = 0) -> Task:
    return Task(id=id, title=f"Task {id}", agent="backend-agent", depends_on=depends_on or [], priority=priority)


class TestTaskGraph:
    def test_single_task_yields_one_batch(self):
        graph = TaskGraph([make_task("t1")])
        batches = list(graph.execution_batches())
        assert len(batches) == 1
        assert batches[0][0].id == "t1"

    def test_independent_tasks_are_in_same_batch(self):
        graph = TaskGraph([make_task("t1"), make_task("t2"), make_task("t3")])
        batches = list(graph.execution_batches())
        assert len(batches) == 1
        assert {t.id for t in batches[0]} == {"t1", "t2", "t3"}

    def test_sequential_dependency_produces_sequential_batches(self):
        graph = TaskGraph([
            make_task("t1"),
            make_task("t2", depends_on=["t1"]),
            make_task("t3", depends_on=["t2"]),
        ])
        batches = list(graph.execution_batches())
        assert [b[0].id for b in batches] == ["t1", "t2", "t3"]

    def test_unknown_dependency_raises(self):
        with pytest.raises(ValueError, match="unknown task"):
            TaskGraph([make_task("t1", depends_on=["nonexistent"])])

    def test_priority_ordering_within_batch(self):
        graph = TaskGraph([
            make_task("t1", priority=1),
            make_task("t2", priority=3),
            make_task("t3", priority=2),
        ])
        batch = list(graph.execution_batches())[0]
        assert [t.id for t in batch] == ["t2", "t3", "t1"]

    def test_len(self):
        graph = TaskGraph([make_task("t1"), make_task("t2")])
        assert len(graph) == 2
