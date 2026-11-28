# Hangman Word Guessing Game

A Python based console Hangman game developed as part of the Datheon Python Programming Internship.

The game randomly selects a word from an external word list and challenges the player to guess it one letter at a time before running out of attempts.

## Features

- Random word selection from an external word list.
- Six incorrect attempts per round.
- Seven progressive ASCII Hangman drawings.
- Real-time display of correctly guessed letters.
- Tracking of previously guessed letters.
- Input validation to prevent invalid entries.
- Duplicate guess prevention.
- Win and loss detection.
- Replay option to start a new round.
- Optional one time hint per round that reveals a hidden letter without consuming an attempt.

## Project Structure

```text
Hangman_Game/
│
├── hangman.py
├── words.txt
└── README.md
```

## Requirements

- Python 3.x
- No external Python packages are required.

The game uses Python's built-in `random` and `pathlib` modules.

## How to Run

1. Clone or download this repository.
2. Open the `Hangman_Game` directory in your terminal or code editor.
3. Ensure that `hangman.py` and `words.txt` are in the same directory.
4. Run the following command:

```bash
python hangman.py
```

On some Windows installations, you may need to use:

```bash
py hangman.py
```

## How to Play

1. The game randomly selects a hidden word.
2. Enter one letter at a time to guess the word.
3. Correct guesses reveal the matching letters.
4. Incorrect guesses reduce your remaining attempts.
5. You have six incorrect attempts before the game ends.
6. Type `hint` to reveal one hidden letter during a round.
7. You can only use one hint per round.
8. After winning or losing, choose whether to play again.

## Implementation Details

The project uses several Python concepts:

- **Functions:** Organize the program into reusable sections, including word loading and individual game rounds.
- **Lists:** Store the word collection and Hangman drawing stages.
- **Sets:** Track guessed letters and prevent duplicate entries.
- **Conditionals:** Handle correct guesses, incorrect guesses, input validation, and game outcomes.
- **Loops:** Keep the guessing process active and allow replaying.
- **List Comprehensions:** Generate the hidden-word display.
- **File Handling:** Read the external word list from `words.txt`.
- **Randomization:** Select secret words and hint letters randomly.

## Error Handling

The program checks that the word list contains valid entries before starting the game. If no usable words are found, it raises a clear error message.

## Future Improvements

Possible improvements include:

- Difficulty levels.
- More detailed word hints.
- A graphical user interface.
- Score tracking across multiple rounds.

## Project Status

Completed core gameplay and optional hint functionality, with testing of the main game flow, replay, and hint restrictions.

---

Developed with Python as part of the Datheon Python Programming Internship.