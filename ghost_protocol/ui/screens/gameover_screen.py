"""Shown when the countdown reaches zero."""

import tkinter as tk

from ghost_protocol.config import COLORS
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font

MESSAGE = """\
The countdown has reached zero.

GHOST sealed every door and shut you out.
The facility keeps its secrets, and the truth
stays buried in the dark.

Your mission has failed, {name}.
Nobody will find out what happened here._"""


class GameOverScreen(Screen):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        state = app.state

        self.title_label = tk.Label(
            self, text="MISSION FAILED", fg=COLORS["red"],
            bg=COLORS["bg"], font=font(44, True))
        self.title_label.pack(pady=(70, 5))

        tk.Label(self, text="> CONNECTION LOST_", fg=COLORS["text_dim"],
                 bg=COLORS["bg"], font=font(14)).pack(pady=(0, 25))

        tk.Label(self, text=MESSAGE.format(name=state.player.username),
                 fg=COLORS["text"], bg=COLORS["bg"], font=font(15),
                 justify="center").pack(pady=10)

        tk.Label(
            self,
            text=(f"CHAPTER REACHED: {state.chapter}     "
                  f"SCORE: {state.score}     "
                  f"CLUES FOUND: {len(state.evidence)}"),
            fg=COLORS["muted_blue"], bg=COLORS["bg"],
            font=font(13, True)).pack(pady=15)

        NeonButton(self, "TRY AGAIN",
                   lambda: app.screens.show("difficulty", player=state.player),
                   width=22).pack(pady=6)
        NeonButton(self, "MAIN MENU",
                   lambda: app.screens.show("home"), width=22).pack(pady=6)

    # ----- red title flicker -----
    def on_show(self) -> None:
        self.schedule(1200, self._flicker)

    def _flicker(self) -> None:
        self.title_label.config(fg=COLORS["text_dim"])
        self.schedule(80, self._restore)

    def _restore(self) -> None:
        self.title_label.config(fg=COLORS["red"])
        self.schedule(1800, self._flicker)