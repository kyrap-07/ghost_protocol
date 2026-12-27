"""Shared fonts and reusable styled widgets."""

import tkinter as tk

from ghost_protocol.config import COLORS, FONT_FAMILY


def font(size: int = 12, bold: bool = False) -> tuple:
    """Return a Tkinter font tuple in the game's terminal font."""
    return (FONT_FAMILY, size, "bold" if bold else "normal")


class NeonButton(tk.Label):
    """A flat terminal-style button with a hover glow."""

    def __init__(self, parent, text: str, command, width: int = 22):
        super().__init__(
            parent,
            text=f"[ {text} ]",
            width=width,
            fg=COLORS["neon_green"],
            bg=COLORS["panel"],
            font=font(16, True),
            pady=10,
            cursor="hand2",
            highlightthickness=1,
            highlightbackground=COLORS["neon_green"],
        )
        self._command = command
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _on_enter(self, _event) -> None:
        self.config(bg=COLORS["neon_green"], fg=COLORS["bg"])

    def _on_leave(self, _event) -> None:
        self.config(bg=COLORS["panel"], fg=COLORS["neon_green"])

    def _on_click(self, _event) -> None:
        self._command()
    

def make_entry(parent, text_variable: tk.StringVar, width: int = 22) -> tk.Entry:
    """A terminal-style text input."""
    return tk.Entry(
        parent,
        textvariable=text_variable,
        width=width,
        font=font(18),
        fg=COLORS["neon_green"],
        bg=COLORS["panel"],
        insertbackground=COLORS["neon_green"],
        relief="flat",
        justify="center",
        highlightthickness=1,
        highlightbackground=COLORS["muted_blue"],
        highlightcolor=COLORS["neon_green"],
    )