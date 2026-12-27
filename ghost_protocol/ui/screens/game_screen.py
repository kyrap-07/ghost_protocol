"""Main gameplay screen: HUD, room canvas, log, panels, timer and puzzles."""

import tkinter as tk
from tkinter import messagebox

from ghost_protocol.config import COLORS, APP_TITLE, DIFFICULTY
from ghost_protocol.core.content_loader import ContentLoader
from ghost_protocol.ui.screens.base_screen import Screen
from ghost_protocol.ui.theme import NeonButton, font
from ghost_protocol.ui.widgets.puzzle_dialogue import PuzzleDialog
from ghost_protocol.ui.widgets.room_canvas import RoomCanvas
from ghost_protocol.ui.widgets.side_panels import ListPanel, MessageLog

LAST_CHAPTER = 2   # raise this as we add chapters
LAST_CHAPTER = 4  


class GameScreen(Screen):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self.state = app.state
        self.chapter = ContentLoader.load_chapter(self.state.chapter)
        self.state.room_id = self.chapter.start_room
        self._chapter_done = False

        self._build_hud()
        self._build_body()

        self.log.write(self.chapter.intro)
        self.log.write("OBJECTIVE: Click objects to examine them "
                       "and find a way forward.")
        self._enter_room(self.state.room_id)
        self._refresh()

    # ---------- layout ----------
    def _build_hud(self) -> None:
        hud = tk.Frame(self, bg=COLORS["panel"], highlightthickness=1,
                       highlightbackground=COLORS["muted_blue"])
        hud.pack(fill="x")

        def label(side: str) -> tk.Label:
            lbl = tk.Label(hud, fg=COLORS["neon_green"], bg=COLORS["panel"],
                           font=font(13, True), padx=15, pady=8)
            lbl.pack(side=side)
            return lbl

        self.agent_label = label("left")
        self.mode_label = label("left")
        self.chapter_label = label("left")
        self.time_label = label("right")
        self.hints_label = label("right")
        self.score_label = label("right")

    def _build_body(self) -> None:
        body = tk.Frame(self, bg=COLORS["bg"])
        body.pack(fill="both", expand=True, padx=10, pady=10)

        side = tk.Frame(body, bg=COLORS["bg"], width=260)
        side.pack(side="right", fill="y", padx=(10, 0))
        side.pack_propagate(False)

        self.inventory_panel = ListPanel(side, "INVENTORY")
        self.inventory_panel.pack(fill="both", expand=True, pady=(0, 10))
        self.evidence_panel = ListPanel(side, "EVIDENCE")
        self.evidence_panel.pack(fill="both", expand=True)
        NeonButton(side, "MENU", lambda: self.app.screens.show("home"),
                   width=12).pack(pady=(10, 0))

        main = tk.Frame(body, bg=COLORS["bg"])
        main.pack(side="left", fill="both", expand=True)

        self.log = MessageLog(main)
        self.log.pack(side="bottom", fill="x", pady=(10, 0))
        self.canvas = RoomCanvas(main, self._on_object_click)
        self.canvas.pack(fill="both", expand=True)

    # ---------- timer ----------
    def on_show(self) -> None:
        self.schedule(1000, self._tick)

    def _tick(self) -> None:
        if self._chapter_done:
            return
        self.state.time_left = max(0, self.state.time_left - 1)
        self.state.elapsed += 1
        self._refresh()
        if self.state.time_left <= 0:
            self._chapter_done = True
            self.app.screens.show("gameover")
            return
        self.schedule(1000, self._tick)

    # ---------- game logic glue ----------
    def _enter_room(self, room_id: str) -> None:
        self.state.room_id = room_id
        self.canvas.show_room(self.chapter.get_room(room_id))

    def _on_object_click(self, obj_id: str) -> None:
        if self._chapter_done:
            return
        room = self.chapter.get_room(self.state.room_id)
        obj = room.get_object(obj_id)
        result = room.interact(obj_id, self.state)
        self.log.write(result.message)
        if result.puzzle is not None:
            PuzzleDialog(self, result.puzzle, self.state,
                         lambda solved: self._puzzle_closed(obj, solved),
                         self._refresh)
        if result.move_to:
            self._enter_room(result.move_to)
            self.log.write(
                f"You are now in: {self.chapter.get_room(result.move_to).name}")
        self._refresh()

    def _puzzle_closed(self, obj, solved: bool) -> None:
        if not solved:
            self._refresh()
            return
        # Each chapter has one keypad-type puzzle; solving it ends the chapter.
        self.log.write(obj.complete(self.state))
        self._chapter_done = True
        number = self.state.chapter
        if number < LAST_CHAPTER:
            self.log.write(f"CHAPTER {number} COMPLETE. Loading the next chapter...")
            self.schedule(2500, self._next_chapter)
        else:
            self.log.write("AUTHORIZATION CONFIRMED. Opening the restoration console...")
            self.schedule(2500, self._final_decision)

    def _next_chapter(self) -> None:
        self.state.chapter += 1
        self.state.time_left = DIFFICULTY[self.state.difficulty]["time_limit"]
        self.app.screens.show("chapter_intro")
        
    def _final_decision(self) -> None:
        self.app.screens.show("decision")
        
    def _final_decision(self) -> None:
        self.app.screens.show("decision")
    # ---------- HUD and panels ----------
    def _refresh(self) -> None:
        s = self.state
        minutes, seconds = divmod(s.time_left, 60)
        self.agent_label.config(text=f"AGENT: {s.player.username}")
        self.mode_label.config(text=f"MODE: {s.difficulty}")
        self.chapter_label.config(text=f"CH {s.chapter}")
        self.time_label.config(text=f"TIME {minutes:02d}:{seconds:02d}")
        self.hints_label.config(text=f"HINTS: {s.hints_left}")
        self.score_label.config(text=f"SCORE: {s.score}")
        self.inventory_panel.set_lines([i.name for i in s.inventory.all()])
        self.evidence_panel.set_lines([e.title for e in s.evidence.all()])