"""Loads chapter content from JSON files."""

import json

from ghost_protocol.models.chapter import Chapter
from ghost_protocol.utils import resource_path


class ContentLoader:
    @staticmethod
    def load_chapter(number: int) -> Chapter:
        path = resource_path(f"data/chapters/chapter{number}.json")
        with open(path, encoding="utf-8") as file:
            return Chapter.from_dict(json.load(file))