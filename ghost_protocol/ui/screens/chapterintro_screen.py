"""Chapter title card shown before each chapter starts."""

from ghost_protocol.ui.screens.typewriter_screen import TypewriterScreen

INTROS = {
    1: ("CHAPTER 1: THE ABANDONED ENTRANCE", """\
Years after the shutdown, you stand at the facility gate.
The lights are dead. Something hums behind the walls.

OBJECTIVE, {name}:
> Search the entrance for hidden objects and clues.
> Find the access key.
> Unlock the way into the facility._"""),
    2: ("CHAPTER 2: THE FORGOTTEN LABORATORY", """\
The security lock releases. Deeper inside, the research
labs wait in the dark.

OBJECTIVE, {name}:
> Search the lab for notes and recordings.
> Decode the message on the whiteboard.
> Find out what the researchers feared._"""),


    3: ("CHAPTER 3: THE HAUNTED SERVER ROOM", """\
Red LEDs blink in the dark. Something here still
runs, long after everyone left.

OBJECTIVE, {name}:
> Examine the corrupted files and servers.
> Study the system log on the admin terminal.
> Find proof of what really happened._"""),
    
            4: ("CHAPTER 4: THE CONTROL CORE", """\
Facility 09 was abandoned after a critical system failure
shut down its central controls. GHOST, the automated system
that ran every door, light and lock, has been offline since.

Everything you have gathered is needed to bring it back.

OBJECTIVE, {name}:
> Reach the central console.
> Reconstruct the incident to authorise restoration.
> Bring the facility back online._"""),
}

class ChapterIntroScreen(TypewriterScreen):
    BUTTON_TEXT = "BEGIN CHAPTER"

    def __init__(self, parent, app):
        self.TITLE, self.TEXT = INTROS[app.state.chapter]
        super().__init__(parent, app, app.state.player)

    def on_continue(self) -> None:
        self.app.screens.show("game")