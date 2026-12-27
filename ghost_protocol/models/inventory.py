"""Items the player carries."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    item_id: str
    name: str
    description: str = ""

    def to_dict(self) -> dict:
        return {"item_id": self.item_id, "name": self.name,
                "description": self.description}

    @classmethod
    def from_dict(cls, data: dict) -> "Item":
        return cls(**data)


class Inventory:
    """Hides its storage behind add/has/remove (encapsulation)."""

    def __init__(self) -> None:
        self._items: dict[str, Item] = {}

    def add(self, item: Item) -> bool:
        """Add an item. Returns False if the player already has it."""
        if item.item_id in self._items:
            return False
        self._items[item.item_id] = item
        return True

    def has(self, item_id: str) -> bool:
        return item_id in self._items

    def remove(self, item_id: str) -> bool:
        return self._items.pop(item_id, None) is not None

    def all(self) -> list[Item]:
        return list(self._items.values())

    def __len__(self) -> int:
        return len(self._items)

    def to_list(self) -> list[dict]:
        return [item.to_dict() for item in self._items.values()]

    @classmethod
    def from_list(cls, data: list[dict]) -> "Inventory":
        inventory = cls()
        for entry in data:
            inventory.add(Item.from_dict(entry))
        return inventory