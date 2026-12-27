"""Small helper functions used across the project."""

import sys 
from pathlib import Path

from ghost_protocol.config import SAVE_FOLDER_NAME


def resource_path(relative_path: str) -> Path:
    """Return the absolute path to a bundled file (works in dev and in PyInstaller)."""
    if hasattr(sys, "_MEIPASS"):
        base = Path(sys._MEIPASS)
    else:
        base = Path(__file__).resolve().parent.parent
    return base / relative_path


def get_save_dir() -> Path:
    """Return (and create if needed) the per-user folder for save files."""
    folder = Path.home() / SAVE_FOLDER_NAME
    folder.mkdir(parents=True, exist_ok=True)
    return folder