"""
game.py
Module handles logic of the game: count number of guess times,
compare each letter to return hints and check the condition of win/lose.
"""
# import is_valid_guess from words.py and the function display from board.py
# import time (used to measure time from round start to finish)

import time
# import board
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

    # Step 3: Second pass - identify misplaced letters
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

    round_data = {
        "difficulty": difficulty,
        "target_word": target_word.lower(),
        "max_tries": get_max_tries(difficulty),
        "board_history": [],
        "attempts_used": 0,
        "start_time": time.perf_counter(),
        "finished": False,
        "won": False,
        "elapsed_time": 0
    }
    
    return round_data

def submit_guess(round_data, guess):
    """Validate and evaluate one guess."""
    
    #Prevent guesses after the round has ended
    if round_data["finished"]:
        return "This round has already ended."
    
    guess = guess.strip().lower()
    
    # Validate the length
    if len(guess) != 5:
        return "Please enter a five-letter word."

    # Validate the guess
    if not is_valid_guess(guess):
        return "Invalid word. Please try again."
    
    # Evaluate the guess
    feedback = evaluate_guess(
        guess,
        round_data["target_word"],
        round_data["difficulty"]
    )

    # Save the guess and feedback
    round_data["board_history"].append((guess, feedback))

    # Count the valid attempt
    round_data["attempts_used"] += 1

    # Check whether the player won
    if guess == round_data["target_word"]:

        round_data["won"] = True
        round_data["finished"] = True

    # Check whether the player lost
    elif round_data["attempts_used"] == round_data["max_tries"]:

        round_data["won"] = False
        round_data["finished"] = True

    # Calculate the completion time if the round ended
    if round_data["finished"]:

        round_data["elapsed_time"] = (
            time.perf_counter() - round_data["start_time"]
        )

    return None

def get_elapsed_time(round_data):
    """Return the current or final elapsed time."""

    if round_data["finished"]:
        return round_data["elapsed_time"]

    return time.perf_counter() - round_data["start_time"]
    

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