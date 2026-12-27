"""Builds the right Puzzle subclass from a JSON dictionary."""

from ghost_protocol.models.puzzles.base import Puzzle
from ghost_protocol.models.puzzles.cipher import CipherPuzzle
from ghost_protocol.models.puzzles.code_lock import CodeLockPuzzle
from ghost_protocol.models.puzzles.log_analysis import LogAnalysisPuzzle
from ghost_protocol.models.puzzles.sequence import SequencePuzzle


def create_puzzle(data: dict) -> Puzzle:
    kind = data["type"]
    common = dict(puzzle_id=data["id"], title=data["title"],
                  points=data.get("points", 25), hints=data.get("hints", []))
    if kind == "code_lock":
        return CodeLockPuzzle(**common, code=data["code"])
    if kind == "cipher":
        return CipherPuzzle(**common, plaintext=data["plaintext"],
                            shift=data["shift"])
    if kind == "log_analysis":
        return LogAnalysisPuzzle(**common, lines=data["lines"],
                                 suspicious=data["suspicious"])
    if kind == "sequence":
        return SequencePuzzle(**common, steps=data["steps"], order=data["order"])
    raise ValueError(f"Unknown puzzle type: {kind}")