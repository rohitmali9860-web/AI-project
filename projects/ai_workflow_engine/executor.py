"""Pipeline execution engine tying together DAG sorting, retries, caching, and telemetry."""
from __future__ import annotations

import time
from typing import Any, Dict, Optional

from .cache import ResultCache
from .dag import WorkflowDAG
from .hooks import EventBus
from .models import PipelineReport, TaskNode, TaskResult, TaskStatus
from .retry import execute_with_retry


class WorkflowEngine:
    """Executes registered TaskNodes in dependency order with retries and TTL caching."""

    def __init__(
        self,
        cache: Optional[ResultCache] = None,
        event_bus: Optional[EventBus] = None,
    ) -> None:
        self.dag = WorkflowDAG()
        self.cache = cache or ResultCache()
        self.events = event_bus or EventBus()

    def register(self, node: TaskNode) -> "WorkflowEngine":
        self.dag.add_node(node)
        return self

    def run(self, initial_context: Optional[Dict[str, Any]] = None) -> PipelineReport:
        start_total = time.perf_counter()
        order = self.dag.topological_sort()
        report = PipelineReport(execution_order=order)
        context: Dict[str, Any] = dict(initial_context or {})
        failed_tasks = set()

        self.events.emit("pipeline.start", {"tasks": order})

        for name in order:
            node = self.dag.get_node(name)
            if any(dep in failed_tasks for dep in node.dependencies):
                failed_tasks.add(name)
                report.results[name] = TaskResult(
                    name=name,
                    status=TaskStatus.SKIPPED,
                    error="Upstream dependency failed",
                    attempts=0,
                )
                self.events.emit("task.skipped", {"task": name})
                continue

            task_inputs = {dep: context[dep] for dep in node.dependencies}
            for k, v in (initial_context or {}).items():
                task_inputs.setdefault(k, v)

            cache_key = (
                self.cache.build_key(name, task_inputs)
                if node.cache_ttl_seconds is not None
                else None
            )

            if cache_key is not None:
                hit, cached_val = self.cache.get(cache_key)
                if hit:
                    context[name] = cached_val
                    report.results[name] = TaskResult(
                        name=name,
                        status=TaskStatus.CACHED,
                        output=cached_val,
                        attempts=0,
                    )
                    self.events.emit("task.cached", {"task": name})
                    continue

            t0 = time.perf_counter()
            self.events.emit("task.start", {"task": name})
            try:
                output, attempts = execute_with_retry(
                    lambda n=node, inp=task_inputs: n.fn(inp),
                    node.retry_policy,
                )
                elapsed_ms = (time.perf_counter() - t0) * 1000.0
                context[name] = output
                if cache_key is not None and node.cache_ttl_seconds is not None:
                    self.cache.set(cache_key, output, node.cache_ttl_seconds)
                report.results[name] = TaskResult(
                    name=name,
                    status=TaskStatus.SUCCEEDED,
                    output=output,
                    attempts=attempts,
                    duration_ms=elapsed_ms,
                )
                self.events.emit(
                    "task.succeeded",
                    {"task": name, "attempts": attempts, "duration_ms": elapsed_ms},
                )
            except Exception as exc:  # noqa: BLE001
                elapsed_ms = (time.perf_counter() - t0) * 1000.0
                failed_tasks.add(name)
                report.results[name] = TaskResult(
                    name=name,
                    status=TaskStatus.FAILED,
                    error=str(exc),
                    attempts=node.retry_policy.max_attempts,
                    duration_ms=elapsed_ms,
                )
                self.events.emit("task.failed", {"task": name, "error": str(exc)})

        report.total_duration_ms = (time.perf_counter() - start_total) * 1000.0
        self.events.emit(
            "pipeline.complete",
            {"succeeded": report.succeeded, "duration_ms": report.total_duration_ms},
        )
        return report
