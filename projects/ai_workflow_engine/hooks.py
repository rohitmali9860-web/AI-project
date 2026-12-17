"""Event telemetry bus for observing workflow lifecycle transitions."""
from __future__ import annotations

from collections import defaultdict
from typing import Any, Callable, DefaultDict, Dict, List

EventHandler = Callable[[str, Dict[str, Any]], None]


class EventBus:
    """Pub/sub event emitter recording lifecycle events and notifying listeners."""

    def __init__(self) -> None:
        self._listeners: DefaultDict[str, List[EventHandler]] = defaultdict(list)
        self.history: List[Dict[str, Any]] = []

    def subscribe(self, event_name: str, handler: EventHandler) -> None:
        self._listeners[event_name].append(handler)

    def emit(self, event_name: str, payload: Dict[str, Any]) -> None:
        record = {"event": event_name, **payload}
        self.history.append(record)
        for handler in self._listeners.get(event_name, []):
            handler(event_name, payload)
        for handler in self._listeners.get("*", []):
            handler(event_name, payload)
