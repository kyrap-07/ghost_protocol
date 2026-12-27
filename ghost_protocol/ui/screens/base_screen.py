"""Base class for every screen in the game."""

import tkinter as tk

from ghost_protocol.config import COLORS


class Screen(tk.Frame):
    """Parent class of all screens. Subclasses override on_show / on_hide."""

    def __init__(self, parent, app):
        super().__init__(parent, bg=COLORS["bg"])
        self.app = app
        self._jobs: list[str] = []

    def schedule(self, delay_ms: int, callback) -> None:
        """Run callback later with after(); remembered so it can be cancelled."""
        self._jobs.append(self.after(delay_ms, callback))

    def on_show(self) -> None:
        """Called right after the screen appears."""

    def on_hide(self) -> None:
        """Called just before the screen is removed. Cancels pending timers."""
        for job in self._jobs:
            self.after_cancel(job)
        self._jobs.clear()