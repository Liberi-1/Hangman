# Hangman - Category Edition

A text-based Hangman game written in Python, built as an individual assignment for
COMP1004J Introduction to Program Construction 1.

## Features

- Answers are loaded dynamically from `answers.txt`; categories are not hard-coded.
- Category menu shows each category and how many answers it contains.
- Play a chosen category or a random category.
- Supports phrases with spaces; spaces are shown from the start.
- Case-insensitive guesses.
- Invalid guesses do not cost a life and are explained to the player.
- One hint per game: reveals a random hidden letter and costs one life.
- 9 lives, with the hangman drawn step by step.
- Handles missing files and invalid lines in `answers.txt` without crashing.

## Files

- `Hangman.py` — main program.
- `answers.txt` — categories and answers, one `category:answer` per line.
- `README.md` — this file.

## How to run

1. Make sure `Hangman.py` and `answers.txt` are in the same folder.
2. Run:

```bash
python Hangman.py