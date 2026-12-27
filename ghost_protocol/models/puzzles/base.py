"""Abstract base class for every puzzle type."""

from abc import ABC, abstractmethod


class Puzzle(ABC):
    def __init__(self, puzzle_id: str, title: str, points: int, hints: list[str]):
        self.puzzle_id = puzzle_id
        self.title = title
        self.points = points
        self._hints = list(hints)
        self._hint_index = 0
        self.attempts = 0

    @abstractmethod
    def get_prompt(self) -> str:
        """Text shown to the player."""

    @abstractmethod
    def check_answer(self, answer: str) -> bool:
        """Return True if the answer is correct."""

    def attempt(self, answer: str) -> bool:
        """Template method: counts the attempt, then asks the subclass."""
        self.attempts += 1
        return self.check_answer(answer)

    def get_hint(self) -> str | None:
        """Return the next hint, or None if there are no more."""
        if self._hint_index >= len(self._hints):
            return None
        hint = self._hints[self._hint_index]
        self._hint_index += 1
        return hint