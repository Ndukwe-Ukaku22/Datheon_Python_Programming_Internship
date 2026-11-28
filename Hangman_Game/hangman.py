
import random
from pathlib import Path


HANGMAN_STAGES = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]


def load_words():
    word_file = Path(__file__).with_name("words.txt")

    with open(word_file, "r", encoding="utf-8") as file:
        words = file.read().splitlines()

    valid_words = [
        word.strip().lower()
        for word in words
        if word.strip().isalpha() and 4 <= len(word.strip()) <= 10
    ]

    return valid_words


words = load_words()

if not words:
    raise ValueError("No valid words found in words.txt.")


def play_game():
    secret_word = random.choice(words)
    guessed_letters = set()
    hint_used = False
    remaining_attempts = 6
    game_over = False

    display_word = [
        letter if letter in guessed_letters else "_"
        for letter in secret_word
    ]

    print("Word to guess:", " ".join(display_word))
    print(HANGMAN_STAGES[0])

    while not game_over:
        print("\nGuessed letters:", ", ".join(sorted(guessed_letters)) or "None")
        print(f"Incorrect attempts remaining: {remaining_attempts}")

        guess = input("\nGuess a letter (or type 'hint'): ").lower().strip()

        # Hint feature
        if guess == "hint":
            if hint_used:
                print("You have already used your hint.")
            else:
                hidden_letters = [
                    letter for letter in secret_word
                    if letter not in guessed_letters
                ]

                if hidden_letters:
                    hint_letter = random.choice(hidden_letters)
                    guessed_letters.add(hint_letter)
                    hint_used = True

                    display_word = [
                        letter if letter in guessed_letters else "_"
                        for letter in secret_word
                    ]

                    print(
                        f"Hint: The letter '{hint_letter.upper()}' "
                        "is in the word."
                    )
                    print("Word:", " ".join(display_word))
                else:
                    print("There are no hidden letters left.")

            continue

        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        # Duplicate guess prevention
        if guess in guessed_letters:
            print("You have already guessed that letter.")
            continue

        guessed_letters.add(guess)

        # Check the guess
        if guess in secret_word:
            print("Correct guess!")

            display_word = [
                letter if letter in guessed_letters else "_"
                for letter in secret_word
            ]

            print("Word:", " ".join(display_word))

        else:
            remaining_attempts -= 1
            print("Incorrect guess!")

        # Display the appropriate Hangman stage
        print(HANGMAN_STAGES[6 - remaining_attempts])

        # Check win condition
        if "_" not in display_word:
            print("\n" + "=" * 35)
            print("       CONGRATULATIONS!")
            print(f"       You guessed the word: {secret_word.upper()}")
            print("=" * 35)
            game_over = True

        # Check loss condition
        elif remaining_attempts == 0:
            print("\n" + "=" * 35)
            print("          GAME OVER!")
            print(f"       The word was: {secret_word.upper()}")
            print("=" * 35)
            game_over = True


# Main program and replay mechanism
def main():
    print("=" * 35)
    print("       WELCOME TO HANGMAN!")
    print("=" * 35)
    print("Guess the hidden word one letter at a time.")
    print("You have 6 incorrect attempts.")
    print("You can use one free hint per round.")
    print("Good luck!")
    print()

    while True:
        play_game()

        play_again = input(
            "\nWould you like to play again? (yes/no): "
        ).lower().strip()

        if play_again not in ("yes", "y"):
            print("\nThanks for playing Hangman. Goodbye!")
            break


if __name__ == "__main__":
    main()
