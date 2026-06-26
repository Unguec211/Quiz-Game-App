# Python Concepts Quiz Game

A responsive desktop quiz game built with Python and Tkinter. It includes:

- Multiple-choice questions
- Score tracking
- Per-question timer
- Level progression through Objects, Functions, and Conditions
- Feedback with explanations after each answer

## Run

```powershell
python quiz_game_app.py
```

If `python` is not available on your system, try:

```powershell
py quiz_game_app.py
```

## How It Works

The app uses three main concepts:

- `Question` objects store each prompt, choices, answer, and explanation.
- `Level` objects group questions and define the timer length.
- `QuizGame` manages the interface, score, timer, and game flow.
