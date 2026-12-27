"""Final screen: restore the facility, then show the completion results."""

import tkinter as tk

from ghost_protocol.config import COLORS, DIFFICULTY
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font

# (progress % at which the line appears, text)
BOOT_LINES = [
    (0, "> Initialising recovery environment..."),
    (15, "> Verifying collected evidence records..."),
    (35, "> Rebuilding GHOST core..."),
    (55, "> Restoring critical facility functions..."),
    (75, "> Releasing security lockdown..."),
    (92, "> Bringing central control system online..."),
]
STEP_MS = 90      # time between progress updates
STEP_SIZE = 2     # percent per update (about 4.5 seconds in total)


class DecisionScreen(Screen):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self.state = app.state
        self._progress = 0
        self._shown_lines = 0
        self._started = False

        tk.Label(self, text="FACILITY 09", fg=COLORS["neon_green"],
                 bg=COLORS["bg"], font=font(36, True)).pack(pady=(40, 0))
        tk.Label(self, text="SYSTEM RESTORATION", fg=COLORS["text_dim"],
                 bg=COLORS["bg"], font=font(18, True)).pack(pady=(0, 20))

        panel = tk.Frame(self, bg=COLORS["panel"], highlightthickness=1,
                         highlightbackground=COLORS["muted_blue"])
        panel.pack(padx=40, ipadx=20, ipady=8)

        def status(text: str) -> tk.Label:
            label = tk.Label(panel, text=text, fg=COLORS["red"],
                             bg=COLORS["panel"], font=font(15, True),
                             anchor="w", width=48)
            label.pack(pady=3, padx=15)
            return label

        self.core_label = status("Central Control System: OFFLINE")
        self.func_label = status("Critical Facility Functions: UNAVAILABLE")
        self.status_label = status("Restoration Status: AWAITING AUTHORIZATION")

        tk.Label(self,
                 text=f"Authorization data on record: "
                      f"{len(self.state.evidence)} clues collected",
                 fg=COLORS["text_dim"], bg=COLORS["bg"],
                 font=font(12)).pack(pady=(12, 0))

        # Boot log and progress bar (hidden once restoration finishes)
        self.log_label = tk.Label(self, text="", fg=COLORS["text"],
                                  bg=COLORS["bg"], font=font(12),
                                  justify="left", anchor="nw",
                                  width=48, height=6)
        self.log_label.pack(pady=(15, 0))
        self.progress_label = tk.Label(self, text="", fg=COLORS["neon_green"],
                                       bg=COLORS["bg"], font=font(14, True))
        self.progress_label.pack(pady=(5, 0))

        # Holds the button first, then the final results
        self.bottom = tk.Frame(self, bg=COLORS["bg"])
        self.bottom.pack(pady=15)
        self.restore_button = NeonButton(self.bottom, "RESTORE FACILITY",
                                         self._start_restore, width=26)
        self.restore_button.pack()

    # ---------- restoration sequence ----------
    def _start_restore(self) -> None:
        if self._started:          # ignore double clicks
            return
        self._started = True
        self.restore_button.pack_forget()
        self.status_label.config(text="Restoration Status: IN PROGRESS",
                                 fg=COLORS["muted_blue"])
        self._step()

    def _step(self) -> None:
        self._progress = min(100, self._progress + STEP_SIZE)
        filled = self._progress // 5
        self.progress_label.config(
            text=f"[{'#' * filled}{'-' * (20 - filled)}] {self._progress:3d}%")

        while (self._shown_lines < len(BOOT_LINES)
               and self._progress >= BOOT_LINES[self._shown_lines][0]):
            self._shown_lines += 1
            shown = [line for _, line in BOOT_LINES[:self._shown_lines]]
            self.log_label.config(text="\n".join(shown))

        if self._progress >= 35:
            self.core_label.config(text="Central Control System: REBOOTING",
                                   fg=COLORS["muted_blue"])
        if self._progress >= 70:
            self.func_label.config(text="Critical Facility Functions: RESTORING",
                                   fg=COLORS["muted_blue"])

        if self._progress >= 100:
            self._finish()
        else:
            self.schedule(STEP_MS, self._step)

    def _finish(self) -> None:
        self.core_label.config(text="Central Control System: ONLINE",
                               fg=COLORS["neon_green"])
        self.func_label.config(text="Critical Facility Functions: AVAILABLE",
                               fg=COLORS["neon_green"])
        self.status_label.config(text="Restoration Status: COMPLETE",
                                 fg=COLORS["neon_green"])
        self.log_label.pack_forget()
        self.progress_label.pack_forget()

        state = self.state
        multiplier = DIFFICULTY[state.difficulty]["score_multiplier"]
        final_score = int(state.score * multiplier)
        minutes, seconds = divmod(getattr(state, "elapsed", 0), 60)

        tk.Label(self.bottom, text="FACILITY RESTORED",
                 fg=COLORS["neon_green"], bg=COLORS["bg"],
                 font=font(28, True)).pack(pady=(5, 0))
        tk.Label(self.bottom, text="GHOST SYSTEM: ONLINE",
                 fg=COLORS["neon_green"], bg=COLORS["bg"],
                 font=font(16, True)).pack()
        tk.Label(self.bottom, text="RESTORATION SUCCESSFUL",
                 fg=COLORS["neon_green"], bg=COLORS["bg"],
                 font=font(16, True)).pack()

        stats = (f"AGENT: {state.player.username}   MODE: {state.difficulty}\n"
                 f"COMPLETION SCORE: {final_score}\n"
                 f"TIME TAKEN: {minutes:02d}:{seconds:02d}\n"
                 f"CLUES DISCOVERED: {len(state.evidence)}")
        tk.Label(self.bottom, text=stats, fg=COLORS["text"], bg=COLORS["bg"],
                 font=font(14), justify="center").pack(pady=12)

        NeonButton(self.bottom, "PLAY AGAIN",
                   lambda: self.app.screens.show("home"), width=26).pack()