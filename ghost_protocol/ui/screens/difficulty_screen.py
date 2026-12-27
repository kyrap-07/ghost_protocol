"""Step 4: choose Easy, Medium or Hard, then start Chapter 1."""

import tkinter as tk

from ghost_protocol.config import COLORS, DIFFICULTY
from ghost_protocol.core.game_state import GameState
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font
from ghost_protocol.ui.screens.chapterintro_screen import ChapterIntroScreen

DESCRIPTIONS = {
    "Easy": ("More hints. Relaxed timer.", COLORS["neon_green"]),
    "Medium": ("Balanced puzzles.", COLORS["muted_blue"]),
    "Hard": ("Fewer hints. Tougher challenges.", COLORS["red"]),
}


class DifficultyScreen(Screen):
    def __init__(self, parent, app, player):
        super().__init__(parent, app)
        self.player = player

        tk.Label(
            self, text="SELECT DIFFICULTY", fg=COLORS["neon_green"],
            bg=COLORS["bg"], font=font(32, True),
        ).pack(pady=(40, 5))

        tk.Label(
            self, text="> CHOOSE YOUR LEVEL OF RISK_", fg=COLORS["text_dim"],
            bg=COLORS["bg"], font=font(14),
        ).pack(pady=(0, 15))

        for name, settings in DIFFICULTY.items():
            tagline, colour = DESCRIPTIONS[name]
            NeonButton(
                self, name.upper(), lambda n=name: self._begin(n)
            ).pack(pady=(10, 2))
            tk.Label(
                self, text=tagline, fg=colour, bg=COLORS["bg"],
                font=font(13, True),
            ).pack()
            minutes = settings["time_limit"] // 60
            tk.Label(
                self,
                text=(f"{minutes} min per chapter  |  {settings['hints']} hints  |  "
                      f"score x{settings['score_multiplier']}"),
                fg=COLORS["text_dim"], bg=COLORS["bg"], font=font(11),
            ).pack()

        NeonButton(
            self, "BACK",
            lambda: app.screens.show("briefing", player=player),
        ).pack(pady=20)

    def _begin(self, difficulty: str) -> None:
        self.app.state = GameState(self.player, difficulty)
        self.app.screens.show("chapter_intro")