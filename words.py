"""
words.py
Module manages vocabulary data: stores word according to 3 difficulty levels, randomly select a secret word and checks the validity of the word that user types in.
"""

# Define 3 difficulty of 5-letter words: EASY_WORDS, MEDIUM_WORDS, HARD_WORDS
# import random
# import 3 word_list.txt files, split and store them as lists

import random

def _read_words_from_file(filename):
    """Helper function to read words from a text file, split them, and store as a list."""
    word_list = []

    with open(filename, "r", encoding="utf-8") as file:
        for word in file.read().split():
            word = word.strip().strip(",").upper()
            if (
                len(word) == 5
                and word.isalpha()
                and word.isascii()
            ):
                word_list.append(word)

    return word_list

# Define 3 difficulty lists of 5-letter words by reading the 3 text files
# (Update the filenames below if your .txt files have different names)

EASY_WORDS = _read_words_from_file("easy_words.txt")
MEDIUM_WORDS = _read_words_from_file("medium_words.txt")
HARD_WORDS = _read_words_from_file("hard_words.txt")


def load_word_bank(difficulty):
    """Return the word list matching the selected difficulty level."""
    # Step 1: Check if difficulty is 'easy', 'medium', or 'hard'
    level = difficulty.strip().lower()
    # Step 2: Return the corresponding 5-letter word list
    if level == "easy":
        return EASY_WORDS
    elif level == "medium":
        return MEDIUM_WORDS
    elif level == "hard":
        return HARD_WORDS
    else:
        raise ValueError("Invalid difficulty")
    


def get_secret_word(word_list):
    """Randomly select one 5-letter word from the word bank."""
    # Step 1: Use random.choice() to pick one word from word_list
    secret_word = random.choice(word_list)
    # Step 2: Convert the word to uppercase and return it
    return secret_word.upper()


def is_valid_guess(guess):
    """Check if the player's guess is a valid 5-letter alphabetic word."""
    # Step 1: Clean whitespace and convert guess to uppercase
    cleaned_guess = guess.strip().upper()
    # Step 2: Check if the length is exactly 5 characters and all characters are letters (A-Z)
    # Step 3: Return True if valid, False otherwise
    if (len(cleaned_guess) == 5
        and cleaned_guess.isalpha()
        and cleaned_guess.isascii()):
        return True
    else:
        return False

def main():
    """Test vocabulary loading and word validation."""

    print("Easy words:", len(EASY_WORDS))
    print("Medium words:", len(MEDIUM_WORDS))
    print("Hard words:", len(HARD_WORDS))
    print("Random easy word:",
          get_secret_word(EASY_WORDS))
    print("Random medium word:",
          get_secret_word(MEDIUM_WORDS))
    print("Random hard word:",
          get_secret_word(HARD_WORDS))
    print("Is APPLE valid?", is_valid_guess("APPLE"))
    print("Is CAT valid?", is_valid_guess("CAT"))

if __name__ == "__main__":
    main()