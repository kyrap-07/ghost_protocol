"""Step 3: the mission briefing."""

from ghost_protocol.ui.screens.typewriter_screen import TypewriterScreen


class BriefingScreen(TypewriterScreen):
    TITLE = "MISSION BRIEFING"
    TEXT = """\
Years ago, a research facility suddenly shut down.
Doors sealed. Screens went dark. Communication was lost.
The incident was never explained, and the facility was abandoned.

YOUR MISSION, {name}:
> Investigate the facility and uncover the truth.
> Search each room for hidden objects, keys and clues.
> Solve puzzles to unlock doors and new areas.
> Connect the evidence to discover what really happened._"""

    BUTTON_TEXT = "CHOOSE DIFFICULTY"

    def on_continue(self) -> None:
        self.app.screens.show("difficulty", player=self.player)