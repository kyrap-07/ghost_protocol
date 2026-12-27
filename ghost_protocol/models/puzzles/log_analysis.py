"""Flag the suspicious lines in a system log."""

from ghost_protocol.models.puzzles.base import Puzzle


class LogAnalysisPuzzle(Puzzle):
    def __init__(self, puzzle_id, title, points, hints,
                 lines: list[str], suspicious: list[int]):
        super().__init__(puzzle_id, title, points, hints)
        self._lines = list(lines)
        self._suspicious = sorted(suspicious)   # hidden (encapsulation)

    def get_prompt(self) -> str:
        numbered = "\n".join(f"{i + 1}. {line}" for i, line in enumerate(self._lines))
        return ("Find the suspicious entries. Type their line numbers "
                f"separated by commas.\n\n{numbered}")

    def check_answer(self, answer: str) -> bool:
        try:
            given = sorted({int(p) for p in str(answer).replace(" ", "").split(",") if p})
        except ValueError:
            return False
        return given == self._suspicious