"""Message log and the inventory/evidence panels."""

import tkinter as tk

from ghost_protocol.config import COLORS, FONT_FAMILY


class MessageLog(tk.Text):
    """Read-only terminal-style log."""

    def __init__(self, parent):
        super().__init__(parent, height=6, wrap="word", bg=COLORS["bg"],
                         fg=COLORS["text"], font=(FONT_FAMILY, 12),
                         relief="flat", state="disabled", padx=10, pady=8,
                         highlightthickness=1,
                         highlightbackground=COLORS["muted_blue"])

    def write(self, message: str) -> None:
        self.config(state="normal")
        self.insert("end", f"> {message}\n\n")
        self.config(state="disabled")
        self.see("end")


class ListPanel(tk.Frame):
    """A titled list of text lines (used for inventory and evidence)."""

    def __init__(self, parent, title: str):
        super().__init__(parent, bg=COLORS["panel"], highlightthickness=1,
                         highlightbackground=COLORS["muted_blue"])
        tk.Label(self, text=title, fg=COLORS["neon_green"], bg=COLORS["panel"],
                 font=(FONT_FAMILY, 13, "bold"), pady=6).pack(fill="x")
        self._body = tk.Label(self, text="", fg=COLORS["text"],
                              bg=COLORS["panel"], font=(FONT_FAMILY, 10),
                              justify="left", anchor="nw", wraplength=230)
        self._body.pack(fill="both", expand=True, padx=8, pady=(0, 8))

    def set_lines(self, lines: list[str]) -> None:
        self._body.config(text="\n\n".join(f"- {line}" for line in lines)
                          if lines else "(empty)")