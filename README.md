<h1 align="center">THE GHOST PROTOCOL</h1>

<p align="center">
  <em>A story-driven cyber-horror mystery and escape-room game.<br>
  Explore. Investigate. Restore GHOST.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/GUI-Tkinter-39ff14" alt="Tkinter">
  <img src="https://img.shields.io/badge/Dependencies-None-brightgreen" alt="No dependencies">
  <img src="https://img.shields.io/badge/Works-Offline-blue" alt="Offline">
</p>

---

## About

Facility 09 was abandoned after a critical system failure shut down its central
control system, **GHOST**. Doors sealed. Screens went dark. Communication was lost.

You enter the facility to investigate what happened, solve puzzles, collect clues
and bring the facility back online. It looks haunted, but the truth is far more
realistic.

Built entirely with **Python and Tkinter** using only the standard library. It
runs fully offline and needs nothing to be installed.

## Features

- **Four chapters** with explorable rooms and clickable objects
- **Four puzzle types:** code lock, Caesar cipher, log analysis and event sequencing
- **Inventory and evidence log** that track keys and clues
- **Three difficulty levels** that change time, hints and score multiplier
- **Countdown timer** for every chapter, with a Mission Failed screen
- **Limited hint system** with progressively more helpful clues
- **Scoring system** with a final completion score
- **Dark cyber-horror theme** with terminal-style text and neon highlights

## Getting Started

**Requirements:** Python 3.10 or newer. No other packages are needed.

```bash
git clone https://github.com/kyrap-07/ghost_protocol.git
cd ghost_protocol
python main.py
```

To run the unit tests:

```bash
python -m unittest discover -v
```

## How to Play

1. Click **NEW GAME** and enter your name.
2. Read the mission briefing and choose a difficulty.
3. Click the highlighted objects in each room to examine them.
4. Solve each chapter's puzzle to move on.
5. In the final room, click **RESTORE FACILITY**.

| Object | What it does |
|---|---|
| Clue | Adds to your **Evidence** panel and earns points |
| Key | Goes into your **Inventory** |
| Door | Opens when you hold the right item |
| Keypad / Terminal | Opens a puzzle |

In a puzzle, type your answer and press **Enter** or click **SUBMIT**.
**HINT** gives a clue but uses one of your limited hints.

### Difficulty

| Level | Description |
|---|---|
| **Easy** | More hints and a relaxed timer |
| **Medium** | Balanced puzzles |
| **Hard** | Fewer hints and tougher challenges |

If the timer reaches zero, the mission fails and you can try again.

## Chapters

| # | Chapter | Puzzle |
|---|---|---|
| 1 | The Abandoned Entrance | Code lock |
| 2 | The Forgotten Laboratory | Caesar cipher |
| 3 | The Haunted Server Room | Log analysis |
| 4 | The Control Core | Event sequencing |

## Project Structure

```
ghost_protocol/
├── main.py                 # entry point
├── ghost_protocol/
│   ├── app.py              # main window
│   ├── config.py           # settings and difficulty levels
│   ├── core/               # game state, content loader, event bus
│   ├── models/             # rooms, objects, inventory, puzzles
│   └── ui/                 # screens, widgets and theme
├── data/chapters/          # story, rooms and puzzles (JSON)
└── tests/                  # unit tests
```

## Programming Concepts

| Concept | Where it is used |
|---|---|
| **Abstraction** | Abstract `Puzzle` and `Interactable` classes |
| **Inheritance** | Four puzzle types extend `Puzzle`. Clue, Key, Door and Keypad extend `Interactable` |
| **Polymorphism** | `Room.interact()` works the same for every object type |
| **Encapsulation** | Private puzzle answers. The inventory is accessed through methods |
| **Event-driven** | Tkinter callbacks, key and mouse bindings, and `after()` timers |
| **File handling** | Chapters are loaded from JSON files |

The game logic in `models/` never imports Tkinter, so it can be unit-tested
without opening a window.

## Known Limitations

- The **CONTINUE** button is a placeholder. Saving and resuming a game is not
  connected yet.

## Author

**Priyanka Jana** · [@kyrap-07](https://github.com/kyrap-07)
