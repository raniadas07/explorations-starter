"""
game.py
Module handles logic of the game: count number of guess times,
compare each letter to return hints and check the condition of win/lose.
"""
# import is_valid_guess từ words.py and the function display from board.py
# import time (used to measure time from round start to finish)

import time
import board
from words import is_valid_guess

def get_max_tries(difficulty):
    """Determine how many guesses the player gets based on difficulty."""
    # Return 6 tries if the mode is 'easy', return 5 tries is the mode is 'medium' or 'hard'
    
    difficulty = difficulty.lower()

    if difficulty == "easy":
        return 6

    elif difficulty == "medium" or difficulty == "hard":
        return 5

    else:
        raise ValueError("Invalid difficulty")

def evaluate_guess(guess, secret_word, difficulty):
    """Compare guess against secret_word and assign tile colors ('GREEN', 'YELLOW', 'GRAY')."""
    
    guess = guess.lower()
    secret_word = secret_word.lower()

    # Step 1: Initialize all letters as GRAY
    feedback = ["GRAY"] * 5

    # Create a list of available secret letters
    remaining_letters = list(secret_word)

    # Step 2: First pass - find exact matches
    for i in range(5):

        if guess[i] == secret_word[i]:
            feedback[i] = "GREEN"
            remaining_letters[i] = None

    # Step 3: Second pass - find letters in the wrong position
    for i in range(5):

        if feedback[i] != "GREEN":

            if guess[i] in remaining_letters:
                feedback[i] = "YELLOW"
                remaining_letters.remove(guess[i])

    # Step 4: Convert GREEN tiles to YELLOW in hard mode
    if difficulty.lower() == "hard":

        for i in range(5):

            if feedback[i] == "GREEN":
                feedback[i] = "YELLOW"

    # Step 5: Return the list of color statuses
    return feedback


def play_round(difficulty, target_word):
    """Run one complete round of Wordle from the first guess to win or loss, track board history,
    and measure time taken from start to finish.
    Return: result, time."""
    
    # Step 1: Determine maximum attempts and display rules
    max_tries = get_max_tries(difficulty)

    target_word = target_word.lower()

    board.print_game_rules(difficulty, max_tries)

    # Step 2: Initialize an empty board history
    board_history = []

    # Display the empty board
    board.display_board(board_history, max_tries)

    # Step 3: Start the timer
    start_time = time.time()

    # Step 4: Loop through each attempt
    for attempt in range(1, max_tries + 1):

        # Get and validate the player's guess
        while True:

            guess = input("Enter your guess: ").strip().lower()

            if len(guess) != 5:
                print("Please enter a five-letter word.")

            elif not is_valid_guess(guess):
                print("Invalid word. Please try again.")

            else:
                break

        # Evaluate the guess and generate color feedback
        feedback = evaluate_guess(guess, target_word, difficulty)

        # Append the guess and feedback to board history
        board_history.append((guess, feedback))

        # Display the updated board
        board.display_board(board_history, max_tries)

        # Check whether the player has won
        if guess == target_word:

            elapsed_time = time.time() - start_time

            board.display_game_results(
                True, target_word, attempt, elapsed_time
            )

            return True, elapsed_time

    # Step 5: Handle a loss if all attempts are used
    elapsed_time = time.time() - start_time

    board.display_game_results(
        False, target_word, max_tries, elapsed_time
    )

    return False, elapsed_time

def main():
    
    board.print_welcome()

    difficulty = input(
        "Choose your difficulty (E = Easy, M = Medium, H = Hard): "
    ).strip().lower()

    while difficulty not in ["e", "m", "h"]:
        print("Invalid difficulty. Please try again.")

        difficulty = input(
            "Choose E, M, or H: "
        ).strip().lower()

    target_word = "apple"

    won, elapsed_time = play_round(difficulty, target_word)
    
if __name__ == "__main__":
    main()