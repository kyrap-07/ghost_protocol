"""Shows the final score, time, clues and the ending achieved."""

import tkinter as tk

from ghost_protocol.config import COLORS, DIFFICULTY
from ghost_protocol.services.ending_resolver import ENDINGS
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font


class ResultsScreen(Screen):
    def __init__(self, parent, app, ending: str):
        super().__init__(parent, app)
        state = app.state
        title, text = ENDINGS[ending]

        multiplier = DIFFICULTY[state.difficulty]["score_multiplier"]
        final_score = int(state.score * multiplier)
        minutes, seconds = divmod(state.elapsed, 60)

        tk.Label(self, text="MISSION COMPLETE", fg=COLORS["neon_green"],
                 bg=COLORS["bg"], font=font(32, True)).pack(pady=(40, 5))
        tk.Label(self, text=f"ENDING: {title}", fg=COLORS["red"],
                 bg=COLORS["bg"], font=font(20, True)).pack(pady=(0, 10))
        tk.Label(self, text=text, fg=COLORS["text"], bg=COLORS["bg"],
                 font=font(13), wraplength=760, justify="center").pack(pady=10)

        stats = (f"AGENT: {state.player.username}     MODE: {state.difficulty}\n\n"
                 f"FINAL SCORE: {final_score}   (base {state.score} x{multiplier})\n"
                 f"TIME TAKEN: {minutes:02d}:{seconds:02d}\n"
                 f"CLUES DISCOVERED: {len(state.evidence)}   "
                 f"(key evidence: {state.evidence.key_count()})")
        tk.Label(self, text=stats, fg=COLORS["neon_green"], bg=COLORS["bg"],
                 font=font(14, True), justify="center").pack(pady=20)

        NeonButton(self, "PLAY AGAIN",
                   lambda: app.screens.show("home")).pack(pady=6)
        NeonButton(self, "EXIT", app.destroy).pack(pady=6)