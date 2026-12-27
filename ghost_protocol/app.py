"""The main application window."""

import tkinter as tk

from ghost_protocol.config import (
    APP_TITLE, WINDOW_WIDTH, WINDOW_HEIGHT, MIN_WIDTH, MIN_HEIGHT, COLORS,
)
from ghost_protocol.core.event_bus import EventBus
from ghost_protocol.ui.screen_manager import ScreenManager
from ghost_protocol.ui.screens.home_screen import HomeScreen
from ghost_protocol.ui.screens.instructions_screen import InstructionsScreen
from ghost_protocol.ui.screens.profile_screen import ProfileScreen
from ghost_protocol.ui.screens.welcome_screen import WelcomeScreen
from ghost_protocol.ui.screens.briefing_screen import BriefingScreen
from ghost_protocol.ui.screens.difficulty_screen import DifficultyScreen
from ghost_protocol.ui.screens.game_screen import GameScreen
from ghost_protocol.ui.screens.chapterintro_screen import ChapterIntroScreen
from ghost_protocol.ui.screens.decision_screen import DecisionScreen
from ghost_protocol.ui.screens.result_screen import ResultsScreen
from ghost_protocol.ui.screens.gameover_screen import GameOverScreen


class App(tk.Tk):
    """Owns the window, the event bus, the screen manager and the current game."""

    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.minsize(MIN_WIDTH, MIN_HEIGHT)
        self.configure(bg=COLORS["bg"])

        self.bus = EventBus()
        self.state = None  # GameState, set when a game starts

        self.screens = ScreenManager(self, self)
        self.screens.register("decision", DecisionScreen)
        self.screens.register("results", ResultsScreen)
        self.screens.register("home", HomeScreen)
        self.screens.register("instructions", InstructionsScreen)
        self.screens.register("profile", ProfileScreen)
        self.screens.register("welcome", WelcomeScreen)
        self.screens.register("briefing", BriefingScreen)
        self.screens.register("difficulty", DifficultyScreen)
        self.screens.register("chapter_intro", ChapterIntroScreen)
        self.screens.register("game", GameScreen)
        self.screens.show("home")