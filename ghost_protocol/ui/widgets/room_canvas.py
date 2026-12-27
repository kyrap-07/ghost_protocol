"""Canvas that draws a room's clickable hotspots."""

import tkinter as tk

from ghost_protocol.config import COLORS, FONT_FAMILY


class RoomCanvas(tk.Canvas):
    """Draws each Interactable as a glowing rectangle. Rects are in percent."""

    def __init__(self, parent, on_object_click):
        super().__init__(parent, bg=COLORS["panel"], highlightthickness=1,
                         highlightbackground=COLORS["muted_blue"])
        self._on_object_click = on_object_click
        self._room = None
        self.bind("<Configure>", lambda _e: self._redraw())

    def show_room(self, room) -> None:
        self._room = room
        self._redraw()

    def _redraw(self) -> None:
        self.delete("all")
        if self._room is None:
            return
        width, height = self.winfo_width(), self.winfo_height()

        self.create_text(width / 2, 28, text=self._room.name.upper(),
                         fill=COLORS["neon_green"],
                         font=(FONT_FAMILY, 20, "bold"))
        self.create_text(width / 2, height - 22, text=self._room.description,
                         fill=COLORS["text_dim"], font=(FONT_FAMILY, 11),
                         width=width - 40)

        for obj in self._room.objects:
            x1, y1, x2, y2 = obj.rect
            px1, py1 = x1 / 100 * width, y1 / 100 * height
            px2, py2 = x2 / 100 * width, y2 / 100 * height
            tag = f"obj:{obj.obj_id}"

            self.create_rectangle(px1, py1, px2, py2, outline=COLORS["muted_blue"],
                                  fill=COLORS["panel_light"], width=2, tags=(tag,))
            self.create_text((px1 + px2) / 2, (py1 + py2) / 2, text=obj.name,
                             fill=COLORS["text"], font=(FONT_FAMILY, 10),
                             width=max(px2 - px1 - 8, 20), tags=(tag,))

            self.tag_bind(tag, "<Enter>",
                          lambda _e, t=tag: self._hover(t, True))
            self.tag_bind(tag, "<Leave>",
                          lambda _e, t=tag: self._hover(t, False))
            self.tag_bind(tag, "<Button-1>",
                          lambda _e, o=obj.obj_id: self._on_object_click(o))

    def _hover(self, tag: str, active: bool) -> None:
        self.configure(cursor="hand2" if active else "")
        for item in self.find_withtag(tag):
            if self.type(item) == "rectangle":
                self.itemconfig(
                    item,
                    outline=COLORS["neon_green"] if active else COLORS["muted_blue"])