"""Decides which ending the player gets. Pure logic, no Tkinter."""

RESTORE_MIN_KEY = 6    # key evidence needed for the good "restore" ending
ALL_KEY = 9            # every key clue in the game (needed for the hidden ending)

CHOICES = ("purge", "restore", "leave", "patch")

ENDINGS = {
    "purge": ("SCORCHED EARTH",
              "You wipe GHOST completely. The doors open and the lights return, "
              "but every log and file is gone. Nobody will ever prove what "
              "happened here."),
    "restore": ("THE TRUTH SURFACES",
                "You restore GHOST and send the full evidence to the authorities. "
                "The phishing attack is exposed and the facility's story is "
                "finally told."),
    "restore_weak": ("HALF THE STORY",
                     "You restore GHOST and file a report, but your evidence is "
                     "thin. The investigators call it an equipment fault. The "
                     "truth stays half buried."),
    "leave": ("STILL RUNNING",
              "You walk away and leave GHOST running. The malware keeps "
              "rewriting it. Somewhere in the dark, the doors are still locked."),
    "patch": ("GHOST REDEEMED",
              "You remove the malware, repair GHOST and preserve every log. "
              "The system is safe, the evidence is intact, and the world learns "
              "what a single fake email can do."),
}


def resolve_ending(choice: str, key_count: int, time_left: int,
                   time_limit: int) -> str:
    """Return an ending id from the final choice and the player's performance."""
    if choice not in CHOICES:
        raise ValueError(f"Unknown choice: {choice}")
    if choice == "purge":
        return "purge"
    if choice == "leave":
        return "leave"
    if choice == "patch":
        fast = time_left >= time_limit / 2
        if key_count >= ALL_KEY and fast:
            return "patch"
        return "restore_weak"
    return "restore" if key_count >= RESTORE_MIN_KEY else "restore_weak"