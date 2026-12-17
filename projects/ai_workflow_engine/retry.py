"""Retry runner and lightweight circuit breaker for resilient task execution."""
from __future__ import annotations

import time
from typing import Callable, Optional, Tuple, TypeVar

from .models import RetryPolicy

T = TypeVar("T")


class CircuitOpenError(RuntimeError):
    """Raised when a circuit breaker rejects execution while open."""


class CircuitBreaker:
    """Tracks consecutive failures and short-circuits failing dependencies."""

    def __init__(self, failure_threshold: int = 3, recovery_seconds: float = 5.0) -> None:
        self.failure_threshold = failure_threshold
        self.recovery_seconds = recovery_seconds
        self._failures = 0
        self._opened_at: Optional[float] = None

    @property
    def is_open(self) -> bool:
        if self._opened_at is None:
            return False
        if (time.monotonic() - self._opened_at) >= self.recovery_seconds:
            self._opened_at = None
            self._failures = 0
            return False
        return True

    def record_success(self) -> None:
        self._failures = 0
        self._opened_at = None

    def record_failure(self) -> None:
        self._failures += 1
        if self._failures >= self.failure_threshold:
            self._opened_at = time.monotonic()


def execute_with_retry(
    fn: Callable[[], T],
    policy: RetryPolicy,
    sleep_fn: Optional[Callable[[float], None]] = None,
) -> Tuple[T, int]:
    """Executes fn according to RetryPolicy, returning (result, attempts)."""
    last_exc: Optional[Exception] = None
    attempts = max(1, policy.max_attempts)
    for attempt in range(1, attempts + 1):
        try:
            return fn(), attempt
        except Exception as exc:  # noqa: BLE001
            last_exc = exc
            if attempt < attempts and sleep_fn is not None:
                delay_sec = policy.delay_for_attempt(attempt + 1) / 1000.0
                if delay_sec > 0:
                    sleep_fn(delay_sec)
    assert last_exc is not None
    raise last_exc
