# Choose Your Adventure

A text-based choose-your-own-adventure game built in Python. Make decisions at each step to explore different paths and reach one of several endings.

---

## What It Does

The game presents a short interactive story. You are prompted for your name, then asked whether you want to play. If you play, you choose a direction (left or right), which leads to different scenes:

- **Left** — You find a river. You can swim across or wait for a boat.
- **Right** — You find a monster. You can fight or run.

Each choice leads to a different outcome (e.g. finding treasure or winning a fight). Invalid or unexpected input results in a “you lose” ending.

---

## How to Play

1. **Run the game** (see [Requirements & Run](#requirements--run) below).
2. **Enter your name** when prompted.
3. **Type `yes` or `y`** when asked if you want to play (anything else ends the game).
4. **Choose a direction:** `left` / `l` or `right` / `r`.
5. **Make the next choice** depending on where you are:
   - At the river: `swim` / `s` or `wait` / `w`
   - At the monster: `fight` / `f` or `run` / `r`

Use the full word or the single-letter shortcut; input is case-insensitive. Typing something invalid at a choice will end the game with “you lose.”

---

## Requirements & Run

- **Python 3.6+** (no external packages; standard library only)
- Run from the project directory:

```bash
python firstAdventure.py
```

Or with Python 3 explicitly:

```bash
python3 firstAdventure.py
```

---

## Technologies

| Area             | Stack / Approach                         |
| ---------------- | ---------------------------------------- |
| **Language**     | Python 3                                 |
| **Dependencies** | None (stdlib only: `input`, `print`)     |
| **Execution**    | Single script, run from the command line |

---

## Developer Focus

From a development perspective, this project emphasizes:

- **Control flow** — Nested `if` / `elif` / `else` to model a small decision tree and multiple endings.
- **Input handling** — Normalizing input with `.lower()` and accepting both full words and single-letter shortcuts for robustness.
- **Branching narrative** — A clear, linear code structure that maps 1:1 to the story branches, making it easy to see how choices lead to outcomes.
- **Input validation** — Any unrecognized choice is treated as a failure path (“you lose”), demonstrating simple validation and default behavior.
- **Minimalism** — No frameworks or external dependencies; the focus is on logic, structure, and readability for learning or extending the story.

Suitable as a base for practicing conditionals, refactoring into functions or data-driven scenes, or adding more branches and endings.
