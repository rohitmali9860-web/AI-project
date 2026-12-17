"""Core data models for AI Workflow Engine."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable, Dict, List, Optional


class TaskStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CACHED = "cached"
    SKIPPED = "skipped"


@dataclass(frozen=True)
class RetryPolicy:
    max_attempts: int = 3
    base_delay_ms: float = 10.0
    backoff_multiplier: float = 2.0

    def delay_for_attempt(self, attempt: int) -> float:
        if attempt <= 1:
            return 0.0
        return self.base_delay_ms * (self.backoff_multiplier ** (attempt - 2))


@dataclass
class TaskNode:
    name: str
    fn: Callable[[Dict[str, Any]], Any]
    dependencies: List[str] = field(default_factory=list)
    retry_policy: RetryPolicy = field(default_factory=RetryPolicy)
    cache_ttl_seconds: Optional[float] = None
    description: str = ""


@dataclass
class TaskResult:
    name: str
    status: TaskStatus
    output: Any = None
    error: Optional[str] = None
    attempts: int = 1
    duration_ms: float = 0.0


@dataclass
class PipelineReport:
    results: Dict[str, TaskResult] = field(default_factory=dict)
    execution_order: List[str] = field(default_factory=list)
    total_duration_ms: float = 0.0

    @property
    def succeeded(self) -> bool:
        return all(
            r.status in (TaskStatus.SUCCEEDED, TaskStatus.CACHED)
            for r in self.results.values()
        )
