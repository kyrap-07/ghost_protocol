"""A tiny publish/subscribe event bus (Observer pattern)."""

from collections import defaultdict
from typing import Callable


class EventBus:
    """Lets objects communicate without direct references to each other."""

    def __init__(self) -> None:
        self._subscribers: dict[str, list[Callable]] = defaultdict(list)

    def subscribe(self, event_name: str, callback: Callable) -> None:
        """Register a callback to run whenever event_name is published."""
        if callback not in self._subscribers[event_name]:
            self._subscribers[event_name].append(callback)

    def unsubscribe(self, event_name: str, callback: Callable) -> None:
        """Remove a previously registered callback (safe if not registered)."""
        if callback in self._subscribers.get(event_name, []):
            self._subscribers[event_name].remove(callback)

    def publish(self, event_name: str, **data) -> None:
        """Call every subscriber of event_name, passing the data as keyword arguments."""
        for callback in list(self._subscribers.get(event_name, [])):
            callback(**data)