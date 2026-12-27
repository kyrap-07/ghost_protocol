"""Step 2: player registration. Creates the Player profile."""

import tkinter as tk

from ghost_protocol.config import COLORS
from ghost_protocol.models.player import Player
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font, make_entry


class ProfileScreen(Screen):
    def __init__(self, parent, app):
        super().__init__(parent, app)

        tk.Label(
            self, text="PLAYER REGISTRATION", fg=COLORS["neon_green"],
            bg=COLORS["bg"], font=font(32, True),
        ).pack(pady=(100, 10))

        tk.Label(
            self, text="> ENTER YOUR NAME_", fg=COLORS["text_dim"],
            bg=COLORS["bg"], font=font(14),
        ).pack(pady=(0, 30))

        self.name_var = tk.StringVar()
        self.entry = make_entry(self, self.name_var)
        self.entry.pack(pady=5, ipady=6)
        self.entry.bind("<Return>", lambda _e: self._submit())

        self.error_label = tk.Label(
            self, text="", fg=COLORS["red"], bg=COLORS["bg"], font=font(12),
        )
        self.error_label.pack(pady=(8, 20))

        NeonButton(self, "CONFIRM", self._submit).pack(pady=6)
        NeonButton(self, "BACK", lambda: app.screens.show("home")).pack(pady=6)

    def on_show(self) -> None:
        self.entry.focus_set()

    def _submit(self) -> None:
        try:
            player = Player(self.name_var.get())
        except ValueError as error:
            self.error_label.config(text=str(error))
            return
        self.app.screens.show("welcome", player=player)