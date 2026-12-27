"""Step 2: the game welcomes the newly created player profile."""

from ghost_protocol.ui.screens.typewriter_screen import TypewriterScreen


class WelcomeScreen(TypewriterScreen):
    TITLE = "ACCESS GRANTED."
    TEXT = """\
Welcome, {name}.

Your investigation begins now.

Last recorded facility activity: UNKNOWN.

Proceed with caution._"""

    def on_continue(self) -> None:
        self.app.screens.show("briefing", player=self.player)