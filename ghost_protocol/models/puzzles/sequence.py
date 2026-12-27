"""Put events in the correct cause-and-effect order."""

from ghost_protocol.models.puzzles.base import Puzzle


class SequencePuzzle(Puzzle):
    def __init__(self, puzzle_id, title, points, hints,
                 steps: list[str], order: list[int]):
        super().__init__(puzzle_id, title, points, hints)
        self._steps = list(steps)
        self._order = list(order)   # hidden (encapsulation)

    def get_prompt(self) -> str:
        numbered = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(self._steps))
        return ("Put these events in the order they happened. "
                f"Type the numbers separated by commas.\n\n{numbered}")

    def check_answer(self, answer: str) -> bool:
        try:
            given = [int(p) for p in str(answer).replace(" ", "").split(",") if p]
        except ValueError:
            return False
        return given == self._order