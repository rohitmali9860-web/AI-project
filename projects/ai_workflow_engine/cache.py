"""Deterministic TTL result cache for workflow task memoization."""
from __future__ import annotations

import hashlib
import json
import time
from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional, Tuple


@dataclass
class _CacheEntry:
    value: Any
    expires_at: float


class ResultCache:
    """In-memory TTL cache keyed by task name and serialized dependency inputs."""

    def __init__(self, clock: Callable[[], float] = time.monotonic) -> None:
        self._clock = clock
        self._store: Dict[str, _CacheEntry] = {}
        self.hits = 0
        self.misses = 0

    @staticmethod
    def build_key(task_name: str, inputs: Dict[str, Any]) -> str:
        payload = json.dumps(inputs, sort_keys=True, default=str).encode("utf-8")
        digest = hashlib.sha256(payload).hexdigest()[:16]
        return f"{task_name}:{digest}"

    def get(self, key: str) -> Tuple[bool, Any]:
        entry = self._store.get(key)
        if entry is None:
            self.misses += 1
            return False, None
        if self._clock() >= entry.expires_at:
            del self._store[key]
            self.misses += 1
            return False, None
        self.hits += 1
        return True, entry.value

    def set(self, key: str, value: Any, ttl_seconds: float) -> None:
        self._store[key] = _CacheEntry(
            value=value,
            expires_at=self._clock() + ttl_seconds,
        )

    def clear(self) -> None:
        self._store.clear()

    @property
    def hit_rate(self) -> float:
        total = self.hits + self.misses
        return (self.hits / total) if total else 0.0
