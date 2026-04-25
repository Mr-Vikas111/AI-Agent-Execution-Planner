"""
observability/tracing.py
OpenTelemetry tracing setup for the orchestration engine.
"""

from __future__ import annotations

import os
from contextlib import contextmanager
from typing import Generator

from opentelemetry import trace
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

_SERVICE_NAME = os.environ.get("OTEL_SERVICE_NAME", "ai-execution")
_OTLP_ENDPOINT = os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT", "http://localhost:4317")


def configure_tracing() -> TracerProvider:
    """
    Configure and register the global OpenTelemetry TracerProvider.
    Call once at application startup.
    """
    resource = Resource.create({"service.name": _SERVICE_NAME})
    provider = TracerProvider(resource=resource)

    exporter = OTLPSpanExporter(endpoint=_OTLP_ENDPOINT, insecure=True)
    provider.add_span_processor(BatchSpanProcessor(exporter))

    trace.set_tracer_provider(provider)
    return provider


def get_tracer(name: str = _SERVICE_NAME) -> trace.Tracer:
    """Return a tracer for the given instrumentation scope."""
    return trace.get_tracer(name)


@contextmanager
def span(name: str, attributes: dict | None = None) -> Generator[trace.Span, None, None]:
    """
    Context manager that wraps a block in a named trace span.

    Usage:
        with span("agent.run", {"agent": "backend-agent"}):
            ...
    """
    tracer = get_tracer()
    with tracer.start_as_current_span(name) as s:
        if attributes:
            for key, value in attributes.items():
                s.set_attribute(key, str(value))
        yield s
