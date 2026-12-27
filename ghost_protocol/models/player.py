"""The Player model. Pure Python, no Tkinter."""

import re


class Player:
    """Represents the person playing. The username is validated (encapsulation)."""

    MIN_LENGTH = 3
    MAX_LENGTH = 16
    RULES = "3-16 characters: letters, numbers or underscore only."
    _PATTERN = re.compile(r"^[A-Za-z0-9_]+$")

    @classmethod
    def is_valid_username(cls, name: str) -> bool:
        name = name.strip()
        return (
            cls.MIN_LENGTH <= len(name) <= cls.MAX_LENGTH
            and cls._PATTERN.match(name) is not None
        )

    def __init__(self, username: str):
        if not self.is_valid_username(username):
            raise ValueError(self.RULES)
        self._username = username.strip()

    @property
    def username(self) -> str:
        return self._username

    def to_dict(self) -> dict:
        return {"username": self._username}

    @classmethod
    def from_dict(cls, data: dict) -> "Player":
        return cls(data["username"])