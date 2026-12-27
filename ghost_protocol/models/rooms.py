"""A room is a named collection of interactable objects."""

from ghost_protocol.models.interactables import (
    Interactable, InteractionResult, create_interactable,
)


class Room:
    def __init__(self, room_id: str, name: str, description: str,
                 objects: list[Interactable]):
        self.room_id = room_id
        self.name = name
        self.description = description
        self._objects = {obj.obj_id: obj for obj in objects}

    @property
    def objects(self) -> list[Interactable]:
        return list(self._objects.values())

    def get_object(self, obj_id: str) -> Interactable:
        return self._objects[obj_id]

    def interact(self, obj_id: str, state) -> InteractionResult:
        # Polymorphism: we don't care whether it's a Clue, Key or Door.
        return self._objects[obj_id].interact(state)

    @classmethod
    def from_dict(cls, data: dict) -> "Room":
        objects = [create_interactable(o) for o in data["objects"]]
        return cls(data["room_id"], data["name"], data["description"], objects)