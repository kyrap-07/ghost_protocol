"""Global constants and difficulty settings for The Ghost Protocol."""

APP_TITLE = "THE GHOST PROTOCOL"

# Window
WINDOW_WIDTH = 1100
WINDOW_HEIGHT = 700
MIN_WIDTH = 900
MIN_HEIGHT = 600

# Saving
SAVE_FOLDER_NAME = ".ghost_protocol"
SAVE_VERSION = 1

# Theme colours (dark cyber-horror)
COLORS = {
    "bg": "#0a0a0f",
    "panel": "#14141c",
    "panel_light": "#1e1e2a",
    "neon_green": "#39ff14",
    "muted_blue": "#4a6fa5",
    "red": "#ff2a2a",
    "text": "#c8d3c8",
    "text_dim": "#6b7a6b",
}

FONT_FAMILY = "Consolas"

# Difficulty settings (time_limit is seconds per chapter)
DIFFICULTY = {
    "Easy":   {"time_limit": 900, "hints": 5, "score_multiplier": 1.0},
    "Medium": {"time_limit": 600, "hints": 3, "score_multiplier": 1.5},
    "Hard":   {"time_limit": 420, "hints": 1, "score_multiplier": 2.0},
}