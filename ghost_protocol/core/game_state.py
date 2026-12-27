"""GameState: everything that must be saved and restored."""

from ghost_protocol.config import DIFFICULTY
from ghost_protocol.models.evidence import EvidenceLog
from ghost_protocol.models.inventory import Inventory
from ghost_protocol.models.player import Player


class GameState:
    """Holds the current run: player, progress, inventory, evidence, flags."""

    def __init__(self, player: Player, difficulty: str = "Medium"):
        if difficulty not in DIFFICULTY:
            raise ValueError(f"Unknown difficulty: {difficulty}")
        settings = DIFFICULTY[difficulty]
        self.player = player
        self.difficulty = difficulty
        self.chapter = 1
        self.room_id = "entrance"
        self.score = 0
        self.hints_left = settings["hints"]
        self.time_left = settings["time_limit"]
        self.elapsed = 0   # total seconds played
        self.inventory = Inventory()
        self.evidence = EvidenceLog()
        self.flags: set[str] = set()

    def to_dict(self) -> dict:
        return {
            "player": self.player.to_dict(),
            "difficulty": self.difficulty,
            "chapter": self.chapter,
            "room_id": self.room_id,
            "score": self.score,
            "hints_left": self.hints_left,
            "time_left": self.time_left,
            "elapsed": self.elapsed,
            "inventory": self.inventory.to_list(),
            "evidence": self.evidence.to_list(),
            "flags": sorted(self.flags),
        }

    @classmethod
    def from_dict(cls, data: dict) -> "GameState":
        state = cls(Player.from_dict(data["player"]), data["difficulty"])
        state.chapter = data["chapter"]
        state.room_id = data.get("room_id", "entrance")
        state.score = data["score"]
        state.hints_left = data["hints_left"]
        state.time_left = data["time_left"]
        state.elapsed = data.get("elapsed", 0)
        state.inventory = Inventory.from_list(data.get("inventory", []))
        state.evidence = EvidenceLog.from_list(data.get("evidence", []))
        state.flags = set(data.get("flags", []))
        return state