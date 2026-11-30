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
    
    if difficulty == "easy":
        return 6

    elif difficulty == "medium" or difficulty == "hard":
        return 5

    else:
        raise ValueError("Invalid difficulty")

def evaluate_guess(guess, secret_word, difficulty):
    """Compare guess against secret_word and assign tile colors ('GREEN', 'YELLOW', 'GRAY')."""
    # Step 1: Initialize a list of 5 'GRAY' statuses
    # Step 2: First pass - mark exact letter & position matches as 'GREEN'
    # Step 3: Second pass - mark letters in the word but in the wrong spot as 'YELLOW'
    # Step 4: If difficulty is 'hard', convert any 'GREEN' tiles to 'YELLOW' (no exact-spot clue)
    # Step 5: Return the list of 5 color statuses
    # Initialize all letters as GRAY
    guess = guess.lower()
    secret_word = secret_word.lower()

    # Initialize all letters as GRAY
    feedback = ["GRAY"] * 5

    # Create a list of available secret letters
    remaining_letters = list(secret_word)

    # First pass: find exact matches
    for i in range(5):

        if guess[i] == secret_word[i]:
            feedback[i] = "GREEN"
            remaining_letters[i] = None

    # Second pass: find letters in the wrong position
    for i in range(5):

        if feedback[i] != "GREEN":

            if guess[i] in remaining_letters:
                feedback[i] = "YELLOW"
                remaining_letters.remove(guess[i])

    # Convert GREEN tiles to YELLOW in hard mode
    if difficulty == "hard":

        for i in range(5):

            if feedback[i] == "GREEN":
                feedback[i] = "YELLOW"

    return feedback


def play_round(difficulty, target_word):
    """Run one complete round of Wordle from the first guess to win or loss, track board history,
    and measure time taken from start to finish.
    Return: result, time."""
    # Step 1: Get max_tries and call board.print_game_rules()
    # Step 2: Initialize an empty list `board_history = []` to store (guess, feedback) pairs
    # Step 3: Record `start_time = time.time()` right before the first guess
    # Step 4: Loop through each attempt from 1 up to max_tries:
    #   - Get and validate user's 5-letter guess from words.is_valid_guess()
    #   - Get color list via evaluate_guess(guess, secret_word, difficulty)
    #   - Append (guess, feedback) to `board_history`
    #   - Call board.display_board(board_history, max_tries) to print full board state
    #   - If the user guess the right secret word: Calculate time, call results and return
    # Step 5: If out of tries:
    #   - Calculate time, call results, and return
    # Determine the number of attempts
    # Determine maximum attempts
    max_tries = get_max_tries(difficulty)

    target_word = target_word.lower()

    # Display game rules
    board.print_game_rules(difficulty, max_tries)

    # Initialize board history
    board_history = []

    # Display empty board
    board.display_board(board_history, max_tries)

    # Start timer
    start_time = time.time()

    # Loop through each attempt
    for attempt in range(1, max_tries + 1):

        # Validate the player's guess
        while True:

            guess = input("Enter your guess: ").strip().lower()

            if len(guess) != 5:
                print("Please enter a five-letter word.")

            elif not is_valid_guess(guess):
                print("Invalid word. Please try again.")

            else:
                break

        # Evaluate the guess
        feedback = evaluate_guess(
            guess, target_word, difficulty
        )

        # Add guess and feedback to board history
        board_history.append((guess, feedback))

        # Display the updated board
        board.display_board(board_history, max_tries)

        # Check for a win
        if guess == target_word:

            elapsed_time = time.time() - start_time

            board.display_game_results(
                True, target_word, attempt, elapsed_time
            )

            return True, elapsed_time

    # Handle a loss after all attempts are used
    elapsed_time = time.time() - start_time

    board.display_game_results(
        False, target_word, max_tries, elapsed_time
    )

    return False, elapsed_time

def main():
    
    board.print_welcome()

    difficulty = input(
        "Choose easy, medium, or hard: "
    ).strip().lower()

    while difficulty not in ["easy", "medium", "hard"]:
        print("Invalid difficulty.")
        difficulty = input("Choose a difficulty: ").strip().lower()

    target_word = "apple"

    won, elapsed_time = play_round(difficulty, target_word)
    
if __name__ == "__main__":
    main()
