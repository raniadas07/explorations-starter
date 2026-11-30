"""
board.py
Module user experience: print welcome, rules regards to each mode, print the board layout turn-by-turn,
a completion timer, and a leaderboard.
"""

# Declare the display color codes for the text box: GREEN_TILE, YELLOW_TILE, GRAY_TILE, RESET_COLOR

GREEN_TILE = "\033[42m"
YELLOW_TILE = "\033[43m"
GRAY_TILE = "\033[100m"
RESET_COLOR = "\033[0m"

#ANSI escape codes

def print_welcome():
    """Display the welcome banner when the game starts."""
    
    print(32*"=")
    print("       Welcome to Wordle!")
    print(32*"=")


def print_game_rules(difficulty, max_tries):
    """Display the rules, number of tries, and color legend for the chosen mode."""

    if difficulty == "E" or difficulty == "e":
        
        print("Difficulty: Easy")
        print("Number of attempts:", max_tries)
        print("Guess the five-letter secret word!")
        print()

        print(GREEN_TILE + " GREEN " + RESET_COLOR,
              "Correct letter and correct position.")

        print(YELLOW_TILE + " YELLOW " + RESET_COLOR,
              "Correct letter but incorrect position.")
        
    elif difficulty == "M" or difficulty == "m":
        
        print("Difficulty: Medium")
        print("Number of attempts:", max_tries)
        print("Guess the five-letter secret word!")
        print()

        print(GREEN_TILE + " GREEN " + RESET_COLOR,
              "Correct letter and correct position.")

        print(YELLOW_TILE + " YELLOW " + RESET_COLOR,
              "Correct letter but incorrect position.")

    elif difficulty == "H" or difficulty == "h":
        
        print("Difficulty: Hard")
        print("Number of attempts:", max_tries)
        print("Guess the five-letter secret word!")
        print()

        print(YELLOW_TILE + " YELLOW " + RESET_COLOR,
              "Correct letter, but position is unknown.")

    print(GRAY_TILE + " GRAY " + RESET_COLOR,
          "No unmatched occurrence of this letter.")
    
    print()

def display_wordle_tiles(guess, feedback):
    """Print the guessed word with Green, Yellow, or Gray colored tiles."""
    # Step 1: Pair each letter in guess with its color status in feedback
    # Step 2: Format each letter with the matching background color (Green/Yellow/Gray)
    # Step 3: Print the row of 5 colored tiles to the console
    for i in range(len(guess)):

        letter = guess[i]
        status = feedback[i]

        if status == "GREEN":
            color = GREEN_TILE

        elif status == "YELLOW":
            color = YELLOW_TILE

        else:
            color = GRAY_TILE

        print(color + " " + letter.upper() + " "
              + RESET_COLOR, end=" ")

    print()

def display_board(board_history, max_tries):
    """ Render the full Wordle board showing all previous guesses
    in color plus empty placeholder rows for remaining attempts."""
    # Step 1: Loop through each (guess, feedback) in `board_history` and print colored tiles
    for guess, feedback in board_history:
        display_wordle_tiles(guess, feedback)
    # Step 2: Calculate remaining_rows = max_tries - len(board_history)
    remaining_rows = max_tries - len(board_history)
    # Step 3: Print empty rows for remaining_rows
    for i in range(remaining_rows):
        print("[ ] [ ] [ ] [ ] [ ]")
        
    print()

def display_game_results(won, secret_word, attempts_used, elapsed_time):
    """Display win/loss message, secret word, and total time taken."""
    # Step 1: Print victory or game-over message with secret_word
    if won:
        print("Congratulations! You guessed the secret word!")
    else:
        print("Game over! You ran out of attempts.")
    # Step 2: Format and print `elapsed_time` 
    print("The secret word was:", secret_word.upper())
    print("Number of attempts used:", attempts_used)
    print(f"Time taken: {elapsed_time:.2f} seconds")

def display_stats(stats):
    """ Display the player's saved statistics loaded from stats.txt."""
    # Step 1: Print total games played, total wins, and win percentage
    # Step 2: Print the fastest win time (best_time) if the player has at least 1 win
    
    total_games = stats["total_games"]
    total_wins = stats["total_wins"]

    if total_games > 0:
        win_percentage = (total_wins / total_games) * 100
    else:
        win_percentage = 0

    print("n===== PLAYER STATISTICS =====")
    print("Total games played:", total_games)
    print("Total wins:", total_wins)
    print(f"Win percentage: {win_percentage:.1f}%")

    if total_wins > 0:
        print(f"Fastest win: {stats['best_time']:.2f} seconds")
    else:
        print("Fastest win: Not yet recorded")

def main():
    #Test the display functions
    
    print_welcome()
    print_game_rules("E", 6)
    board_history = [
        ("CRANE", ["GRAY", "GRAY", "YELLOW", "GRAY", "GREEN"]),
        ("PLATE", ["YELLOW", "YELLOW", "YELLOW", "GRAY", "GREEN"])
    ]

    display_board(board_history, 6)
    # display_board([], 6)
    guess = "PLATE"
    feedback = ["GREEN", "GREEN", "GREEN", "YELLOW", "GRAY"]
    display_wordle_tiles(guess, feedback)

    display_game_results(False, "apple", 6, 97.52)
    
    stats = {
        "total_games": 10,
        "total_wins": 7,
        "best_time": 35.42
    }

    display_stats(stats)
    
if __name__ == "__main__":
    main()
