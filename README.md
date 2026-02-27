# Catch a Turtle

A simple click-based game built with Python's Turtle graphics library. Players have 15 seconds to click a moving turtle as many times as possible. High scores are saved and displayed on a leaderboard at the end of each session.

---

## Project Files

| File | Description |
|---|---|
| `a121_catch_a_turtle.py` | Main game file. Run this to start the game. |
| `leaderboard.py` | Leaderboard module. Handles reading, writing, and displaying scores. |
| `a122_leaderboard.txt` | Auto-generated file that stores the top 5 scores. |

---

## Requirements

- Python 3.x
- No third-party libraries required. The following standard libraries are used:
  - `turtle` (built into Python)
  - `random` (built into Python)

---

## How to Run

1. Download all project files and place them in the same folder.
2. Open a terminal or command prompt and navigate to that folder.
3. Run the following command:

```
python a121_catch_a_turtle.py
```

4. Enter your name when prompted in the terminal.
5. Click the turtle on screen to start the game.

---

## How to Play

- Enter your name in the terminal before the window opens.
- Once the game window appears, click the turtle to begin.
- Each successful click scores one point and moves the turtle to a new random position.
- The turtle also changes color and size with each click.
- You have 15 seconds to score as many points as possible.
- When the timer runs out, the leaderboard is displayed on screen.

---

## Leaderboard

- The top 5 scores are saved in `a122_leaderboard.txt`.
- This file is created automatically the first time a player makes the top 5.
- If the file already exists, new scores are compared against the current entries.
- The leaderboard is sorted in descending order and only the top 5 are kept.
- The leaderboard is displayed on screen at the end of every game.

---

## File Structure

```
project-folder/
│
├── a121_catch_a_turtle.py   # Main game
├── leaderboard.py           # Leaderboard module
├── a122_leaderboard.txt     # Score storage (auto-created)
└── README.md                # Project documentation
```

---

## Notes

- Do not rename or move `leaderboard.py` out of the project folder, as the main game imports it directly.
- The leaderboard text file uses comma-separated values in the format: `name, score`.
- If the leaderboard file is deleted, it will be recreated automatically on the next qualifying game.# Clicker-Game-
