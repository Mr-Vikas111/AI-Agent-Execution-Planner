"""
observability/metrics.py
Prometheus metrics for the orchestration engine.
"""

from __future__ import annotations

from prometheus_client import Counter, Gauge, Histogram, start_http_server

# --- Counters ---

tasks_total = Counter(
    "orchestration_tasks_total",
    "Total number of agent tasks dispatched",
    ["agent", "status"],  # status: started | completed | failed
)

goals_total = Counter(
    "orchestration_goals_total",
    "Total number of orchestration goals processed",
    ["status"],  # status: completed | failed
)

tool_invocations_total = Counter(
    "orchestration_tool_invocations_total",
    "Total number of tool invocations by agents",
    ["tool", "agent", "status"],
)

# --- Histograms ---

task_duration_seconds = Histogram(
    "orchestration_task_duration_seconds",
    "Time taken to complete an agent task",
    ["agent"],
    buckets=[1, 5, 15, 30, 60, 120, 300],
)

goal_duration_seconds = Histogram(
    "orchestration_goal_duration_seconds",
    "End-to-end time to complete an orchestration goal",
    buckets=[5, 15, 30, 60, 120, 300, 600],
)

# --- Gauges ---

active_tasks = Gauge(
    "orchestration_active_tasks",
    "Number of agent tasks currently running",
)


def start_metrics_server(port: int = 9090) -> None:
    """Start the Prometheus metrics HTTP server."""
    start_http_server(port)
