"""Switches between screens inside the single main window."""

from ghost_protocol.ui.screens.base_screen import Screen


class ScreenManager:
    """Creates screens by name and shows one at a time."""

    def __init__(self, container, app):
        self._container = container
        self._app = app
        self._registry: dict[str, type[Screen]] = {}
        self._current: Screen | None = None

    def register(self, name: str, screen_class: type[Screen]) -> None:
        self._registry[name] = screen_class

    def show(self, name: str, **kwargs) -> None:
        """Remove the current screen and build a fresh one."""
        if self._current is not None:
            self._current.on_hide()
            self._current.destroy()

        screen = self._registry[name](self._container, self._app, **kwargs)
        screen.pack(fill="both", expand=True)
        self._current = screen
        screen.on_show()