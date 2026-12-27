"""Main menu with a flickering title."""

import random
import tkinter as tk
from tkinter import messagebox

from ghost_protocol.config import COLORS, APP_TITLE
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font


class HomeScreen(Screen):
    def __init__(self, parent, app):
        super().__init__(parent, app)

        self.title_label = tk.Label(
            self, text=APP_TITLE, fg=COLORS["neon_green"],
            bg=COLORS["bg"], font=font(44, True),
        )
        self.title_label.pack(pady=(90, 5))

        tk.Label(
            self, text="> SYSTEM STATUS: UNKNOWN_", fg=COLORS["text_dim"],
            bg=COLORS["bg"], font=font(14),
        ).pack(pady=(0, 50))

        NeonButton(self, "NEW GAME", self._start).pack(pady=8)
        NeonButton(self, "CONTINUE", self._continue).pack(pady=8)
        NeonButton(self, "INSTRUCTIONS", self._instructions).pack(pady=8)
        NeonButton(self, "EXIT", self.app.destroy).pack(pady=8)

    # ----- button handlers (event-driven) -----
    def _start(self) -> None:
        self.app.screens.show("profile")

    def _continue(self) -> None:
        messagebox.showinfo(APP_TITLE, "No saved game found yet.")

    def _instructions(self) -> None:
        self.app.screens.show("instructions")

    # ----- title flicker effect -----
    def on_show(self) -> None:
        self.schedule(2000, self._flicker)

    def _flicker(self) -> None:
        self.title_label.config(fg=COLORS["red"])
        self.schedule(90, self._restore_title)

    def _restore_title(self) -> None:
        self.title_label.config(fg=COLORS["neon_green"])
        self.schedule(random.randint(1500, 4000), self._flicker)