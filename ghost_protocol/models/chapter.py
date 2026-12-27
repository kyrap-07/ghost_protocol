"""A chapter is a set of rooms plus an intro text."""

from ghost_protocol.models.rooms import Room


class Chapter:
    def __init__(self, number: int, title: str, intro: str,
                 start_room: str, rooms: list[Room]):
        self.number = number
        self.title = title
        self.intro = intro
        self.start_room = start_room
        self._rooms = {room.room_id: room for room in rooms}

    @property
    def rooms(self) -> list[Room]:
        return list(self._rooms.values())

    def get_room(self, room_id: str) -> Room:
        return self._rooms[room_id]

    @classmethod
    def from_dict(cls, data: dict) -> "Chapter":
        rooms = [Room.from_dict(r) for r in data["rooms"]]
        return cls(data["chapter_id"], data["title"], data["intro"],
                   data["start_room"], rooms)