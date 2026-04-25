"""
orchestration/queues/celery_app.py
Celery application configuration for async task execution.
"""

import os

from celery import Celery

BROKER_URL = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379/0")
RESULT_BACKEND = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379/1")

app = Celery(
    "ai_execution",
    broker=BROKER_URL,
    backend=RESULT_BACKEND,
    include=["orchestration.queues.workers"],
)

app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    task_routes={
        "orchestration.queues.workers.run_agent_task": {"queue": "agents"},
    },
)
