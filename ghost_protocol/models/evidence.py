"""Evidence the player has collected during the investigation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Evidence:
    evidence_id: str
    title: str
    is_key: bool = False  # key evidence affects the ending

    def to_dict(self) -> dict:
        return {"evidence_id": self.evidence_id, "title": self.title,
                "is_key": self.is_key}

    @classmethod
    def from_dict(cls, data: dict) -> "Evidence":
        return cls(**data)


class EvidenceLog:
    def __init__(self) -> None:
        self._entries: dict[str, Evidence] = {}

    def add(self, evidence: Evidence) -> bool:
        """Log evidence. Returns False if it was already logged."""
        if evidence.evidence_id in self._entries:
            return False
        self._entries[evidence.evidence_id] = evidence
        return True

    def has(self, evidence_id: str) -> bool:
        return evidence_id in self._entries

    def all(self) -> list[Evidence]:
        return list(self._entries.values())

    def key_count(self) -> int:
        return sum(1 for e in self._entries.values() if e.is_key)

    def __len__(self) -> int:
        return len(self._entries)

    def to_list(self) -> list[dict]:
        return [e.to_dict() for e in self._entries.values()]

    @classmethod
    def from_list(cls, data: list[dict]) -> "EvidenceLog":
        log = cls()
        for entry in data:
            log.add(Evidence.from_dict(entry))
        return log