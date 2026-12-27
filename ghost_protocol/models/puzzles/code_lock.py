"""A numeric code lock."""

from ghost_protocol.models.puzzles.base import Puzzle


class CodeLockPuzzle(Puzzle):
    def __init__(self, puzzle_id, title, points, hints, code: str):
        super().__init__(puzzle_id, title, points, hints)
        self._code = code  # hidden from outside (encapsulation)

    def get_prompt(self) -> str:
        return f"Enter the {len(self._code)}-digit security code."

    def check_answer(self, answer: str) -> bool:
        return str(answer).strip() == self._code