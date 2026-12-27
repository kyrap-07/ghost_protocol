"""Popup window where the player solves a puzzle."""

import tkinter as tk

from ghost_protocol.config import COLORS
from ghost_protocol.ui.theme import NeonButton, font, make_entry


class PuzzleDialog(tk.Toplevel):
    def __init__(self, parent, puzzle, state, on_close, on_update):
        super().__init__(parent)
        self.puzzle = puzzle
        self.state = state
        self._on_close = on_close
        self._on_update = on_update
        self._finished = False

        self.title(puzzle.title)
        self.configure(bg=COLORS["bg"])
        self.geometry("640x620")
        self.resizable(False, False)
        self.transient(parent.winfo_toplevel())
        self.protocol("WM_DELETE_WINDOW", lambda: self._close(False))

        tk.Label(self, text=puzzle.title.upper(), fg=COLORS["neon_green"],
                 bg=COLORS["bg"], font=font(20, True)).pack(pady=(25, 8))
        tk.Label(self, text=puzzle.get_prompt(), fg=COLORS["text"],
                 bg=COLORS["bg"], font=font(13), wraplength=460).pack(pady=(0, 15))

        self.answer_var = tk.StringVar()
        self.entry = make_entry(self, self.answer_var, width=14)
        self.entry.pack(ipady=6)
        self.entry.bind("<Return>", lambda _e: self._submit())

        self.message = tk.Label(self, text="", fg=COLORS["red"], bg=COLORS["bg"],
                                font=font(12), wraplength=460)
        self.message.pack(pady=12)

        NeonButton(self, "SUBMIT", self._submit, width=14).pack(pady=4)
        NeonButton(self, "HINT", self._hint, width=14).pack(pady=4)
        NeonButton(self, "CLOSE", lambda: self._close(False), width=14).pack(pady=4)

        self.wait_visibility()
        self.grab_set()
        self.entry.focus_set()

    def _submit(self) -> None:
        if self.puzzle.attempt(self.answer_var.get()):
            self.message.config(text="ACCESS GRANTED.", fg=COLORS["neon_green"])
            self.after(700, lambda: self._close(True))
        else:
            self.message.config(text="ACCESS DENIED. Wrong answer.", fg=COLORS["red"])
            self.answer_var.set("")

    def _hint(self) -> None:
        if self.state.hints_left <= 0:
            self.message.config(text="No hints left.", fg=COLORS["red"])
            return
        hint = self.puzzle.get_hint()
        if hint is None:
            self.message.config(text="No more hints for this puzzle.",
                                fg=COLORS["red"])
            return
        self.state.hints_left -= 1
        self.message.config(text=f"HINT: {hint}", fg=COLORS["muted_blue"])
        self._on_update()

    def _close(self, solved: bool) -> None:
        if self._finished:
            return
        self._finished = True
        self.grab_release()
        self.destroy()
        self._on_close(solved)