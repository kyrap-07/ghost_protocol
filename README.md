README
THE GHOST PROTOCOL

A story-driven cyber-horror mystery and escape-room game for one player. Built with Python and Tkinter (standard library only). Works fully offline.

Submitted by : PRIYANKA JANA (RA2511026010141)
Folder Contents
Item	Description
main.py	Start the game from here
ghost_protocol/	Source code (models, services, UI screens)
data/chapters/	Story, rooms and puzzles for the four chapters (JSON)
tests/	Unit tests
GhostProtocol.exe	Ready-to-play version (if included in the submission)
How to Run

Option 1: Windows executable Double-click GhostProtocol.exe. Nothing needs to be installed.

Option 2: From source

Install Python 3.10 or newer (tick "Add Python to PATH").
Open a terminal in the project folder (the one containing main.py).
Run:
python main.py

To run the unit tests:

python -m unittest discover -v
Story

Facility 09 was abandoned after a critical system failure shut down its central control system, GHOST. You enter the facility to investigate what happened and bring the facility back online.

How to Play
Click NEW GAME and enter your name.
Read the briefing and choose a difficulty:
Easy: more hints and a relaxed timer
Medium: balanced puzzles
Hard: fewer hints and tougher challenges
Click the highlighted objects in each room to examine them.
Clues go into the Evidence panel.
Keys go into the Inventory panel.
Doors open when you have the right item.
Keypads and terminals open a puzzle.
In a puzzle, type your answer and press Enter or click SUBMIT. HINT gives a clue but uses one of your limited hints.
Solving a chapter's puzzle takes you to the next chapter.
In the final room, click RESTORE FACILITY. Your score, time taken and clues discovered are shown at the end.
Chapters
Chapter	Place	Puzzle type
1	The Abandoned Entrance	Code lock
2	The Forgotten Laboratory	Caesar cipher
3	The Haunted Server Room	Log analysis
4	The Control Core	Event sequencing
Timer

Each chapter has a countdown. If it reaches zero, the game stops and shows MISSION FAILED. Choose TRY AGAIN or MAIN MENU to play again.

Programming Concepts Used
Object-oriented programming: classes, constructors, encapsulation, abstraction (Puzzle, Interactable), inheritance and polymorphism
Event-driven programming: Tkinter callbacks, bindings and after() timers
File handling: chapter data is loaded from JSON files
Known Limitation

The CONTINUE button is a placeholder. Saving and resuming a game is not connected yet, so each game starts from the beginning.
