"""A Caesar-cipher puzzle."""

from ghost_protocol.models.puzzles.base import Puzzle


class CipherPuzzle(Puzzle):
    def __init__(self, puzzle_id, title, points, hints,
                 plaintext: str, shift: int):
        super().__init__(puzzle_id, title, points, hints)
        self._plaintext = plaintext.upper()   # hidden (encapsulation)
        self._shift = shift

    def _encode(self) -> str:
        out = []
        for ch in self._plaintext:
            if ch.isalpha():
                out.append(chr((ord(ch) - 65 + self._shift) % 26 + 65))
            else:
                out.append(ch)
        return "".join(out)

    def get_prompt(self) -> str:
        return f"Decode the message on the whiteboard:\n\n{self._encode()}"

    def check_answer(self, answer: str) -> bool:
        return str(answer).strip().upper() == self._plaintext