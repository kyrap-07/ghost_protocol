"""Base class for screens that type their text out like a terminal."""

import tkinter as tk

from ghost_protocol.config import COLORS
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font

TYPE_DELAY_MS = 18
CHARS_PER_TICK = 2


class TypewriterScreen(Screen):
    """Subclasses set TITLE, TEXT, BUTTON_TEXT and implement on_continue()."""

    TITLE = ""
    TEXT = ""
    BUTTON_TEXT = "CONTINUE"

    def __init__(self, parent, app, player):
        super().__init__(parent, app)
        self.player = player
        self._full_text = self.TEXT.format(name=player.username)
        self._index = 0
        self._typing = True

        tk.Label(
            self, text=self.TITLE, fg=COLORS["neon_green"],
            bg=COLORS["bg"], font=font(36, True),
        ).pack(pady=(70, 25))

        self.body = tk.Label(
            self, text="", fg=COLORS["text"], bg=COLORS["bg"],
            font=font(15), justify="left", anchor="nw", width=64, height=12,
        )
        self.body.pack(pady=5)

        self.button = NeonButton(self, "SKIP", self._on_button)
        self.button.pack(pady=20)

    def on_continue(self) -> None:
        raise NotImplementedError("Subclasses decide where to go next.")

    def on_show(self) -> None:
        self.schedule(TYPE_DELAY_MS, self._type_next)

    def _type_next(self) -> None:
        if not self._typing:
            return
        self._index = min(self._index + CHARS_PER_TICK, len(self._full_text))
        self.body.config(text=self._full_text[:self._index])
        if self._index < len(self._full_text):
            self.schedule(TYPE_DELAY_MS, self._type_next)
        else:
            self._finish_typing()

    def _finish_typing(self) -> None:
        self._typing = False
        self.body.config(text=self._full_text)
        self.button.config(text=f"[ {self.BUTTON_TEXT} ]")

    def _on_button(self) -> None:
        if self._typing:
            self._finish_typing()
        else:
            self.on_continue()