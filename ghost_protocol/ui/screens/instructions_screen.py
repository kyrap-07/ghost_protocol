"""How-to-play screen."""

import tkinter as tk

from ghost_protocol.config import COLORS
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font

INSTRUCTIONS = """\
THE GAMEPLAY LOOP
  Explore a room
  > Find hidden objects and clues
  > Solve puzzles
  > Unlock doors and new areas
  > Discover the truth

HOW TO PLAY
  > Click objects in a room to examine them.
  > Keys go into your inventory. Clues go into your evidence log.
  > Hints are limited. The clock is running.
  > Your choices and evidence decide the ending.
"""


class InstructionsScreen(Screen):
    def __init__(self, parent, app):
        super().__init__(parent, app)

        tk.Label(
            self, text="INSTRUCTIONS", fg=COLORS["neon_green"],
            bg=COLORS["bg"], font=font(32, True),
        ).pack(pady=(60, 30))

        tk.Label(
            self, text=INSTRUCTIONS, fg=COLORS["text"], bg=COLORS["bg"],
            font=font(15), justify="left",
        ).pack(pady=10)

        NeonButton(self, "BACK", lambda: app.screens.show("home")).pack(pady=30)