"""Objects the player can click inside a room."""

from abc import ABC, abstractmethod
from dataclasses import dataclass

from ghost_protocol.models.evidence import Evidence
from ghost_protocol.models.inventory import Item
from ghost_protocol.models.puzzles.factory import create_puzzle


@dataclass
class InteractionResult:
    """What happened when the player clicked an object."""
    message: str
    changed: bool = False          # True if the game state changed
    move_to: str | None = None     # room id to travel to, if any
    puzzle: object | None = None   # a Puzzle to open, if any


class Interactable(ABC):
    """Abstract base class. rect is (x1, y1, x2, y2) in percent of the room."""

    def __init__(self, obj_id: str, name: str, rect, description: str = ""):
        self.obj_id = obj_id
        self.name = name
        self.rect = tuple(rect)
        self.description = description

    @abstractmethod
    def interact(self, state) -> InteractionResult:
        """Do whatever clicking this object does."""


class Clue(Interactable):
    def __init__(self, obj_id, name, rect, text, evidence: Evidence,
                 points: int = 10, description: str = ""):
        super().__init__(obj_id, name, rect, description)
        self.text = text
        self.evidence = evidence
        self.points = points

    def interact(self, state) -> InteractionResult:
        if state.evidence.add(self.evidence):
            state.score += self.points
            return InteractionResult(self.text, changed=True)
        return InteractionResult(self.text + "\n(Already logged as evidence.)")


class Key(Interactable):
    def __init__(self, obj_id, name, rect, item: Item,
                 points: int = 10, description: str = ""):
        super().__init__(obj_id, name, rect, description)
        self.item = item
        self.points = points

    def interact(self, state) -> InteractionResult:
        if state.inventory.add(self.item):
            state.score += self.points
            return InteractionResult(f"You pick up: {self.item.name}.", changed=True)
        return InteractionResult(f"You already took the {self.item.name}.")


class Door(Interactable):
    def __init__(self, obj_id, name, rect, leads_to: str,
                 requires_item: str | None = None,
                 locked_message: str = "It is locked.",
                 unlock_message: str = "The door opens.",
                 description: str = ""):
        super().__init__(obj_id, name, rect, description)
        self.leads_to = leads_to
        self.requires_item = requires_item
        self.locked_message = locked_message
        self.unlock_message = unlock_message

    def interact(self, state) -> InteractionResult:
        flag = f"unlocked:{self.obj_id}"
        if flag in state.flags:
            return InteractionResult("You go through.", move_to=self.leads_to)
        if self.requires_item is None or state.inventory.has(self.requires_item):
            state.flags.add(flag)
            return InteractionResult(self.unlock_message, changed=True,
                                     move_to=self.leads_to)
        return InteractionResult(self.locked_message)


class Keypad(Interactable):
    """Opens a puzzle. Once solved, the object stays solved."""

    def __init__(self, obj_id, name, rect, puzzle,
                 success_message: str = "ACCESS GRANTED.",
                 description: str = ""):
        super().__init__(obj_id, name, rect, description)
        self.puzzle = puzzle
        self.success_message = success_message

    @property
    def solved_flag(self) -> str:
        return f"solved:{self.puzzle.puzzle_id}"

    def interact(self, state) -> InteractionResult:
        if self.solved_flag in state.flags:
            return InteractionResult("The keypad is unlocked. The way is open.")
        return InteractionResult(f"{self.name}: {self.puzzle.get_prompt()}",
                                 puzzle=self.puzzle)

    def complete(self, state) -> str:
        """Called by the screen when the puzzle is solved."""
        if self.solved_flag not in state.flags:
            state.flags.add(self.solved_flag)
            state.score += self.puzzle.points
        return self.success_message


def create_interactable(data: dict) -> Interactable:
    """Factory: build the right subclass from a JSON dictionary."""
    kind = data["type"]
    common = dict(obj_id=data["id"], name=data["name"], rect=data["rect"],
                  description=data.get("description", ""))
    if kind == "clue":
        return Clue(**common, text=data["text"],
                    evidence=Evidence.from_dict(data["evidence"]),
                    points=data.get("points", 10))
    if kind == "key":
        return Key(**common, item=Item.from_dict(data["item"]),
                   points=data.get("points", 10))
    if kind == "door":
        return Door(**common, leads_to=data["leads_to"],
                    requires_item=data.get("requires_item"),
                    locked_message=data.get("locked_message", "It is locked."),
                    unlock_message=data.get("unlock_message", "The door opens."))
    if kind == "keypad":
        return Keypad(**common, puzzle=create_puzzle(data["puzzle"]),
                      success_message=data.get("success_message", "ACCESS GRANTED."))
    raise ValueError(f"Unknown object type: {kind}")