"""
main.py
Manages the difficulty selection menu, coordinates other modules, and maintains the game loop (including the "Play again?" Yes/No prompt).
"""

# import fucntions from words.py, game.py, và board.py
import words
import game
import board

def load_stats(filename="stats.txt"):
    """Create a fresh stats file with default values and return the dictionary."""
    stats = {"games_played": 0, "wins": 0, "losses": 0, "best_time": None}
    save_stats(stats, filename)
    return stats    

def reset_stats(filename="stats.txt"):
    """Reset all saved statistics in stats.txt back to zero."""
    # Step 1: Create a clean default dictionary {"games_played": 0, "wins": 0, "losses": 0, "best_time": None}
    clean_stats = {"games_played": 0, "wins": 0, "losses": 0, "best_time": None}
    # Step 2: Overwrite `filename` with the reset dictionary and return it
    save_stats(clean_stats, filename)
    return clean_stats

def update_stats(stats, won, elapsed_time, filename="stats.txt"):
    """Update stats after a round and save them back to stats.txt."""
    # Step 1: Append stats"games_played" by 1
    stats["games_played"] += 1
    # Step 2: If `won` is True:
    #   - Append stats["wins"] by 1
    #   - If stats["best_time"] is None or elapsed_time < stats["best_time"]:
    #       update stats["best_time"] = elapsed_time
    if won:
        stats["wins"] += 1
        if stats["best_time"] is None or elapsed_time < stats["best_time"]:
           stats["best_time"] = elapsed_time 
    # Step 3: Else (`won` is False): Append stats["losses"] by 1
    else:
        stats["losses"] += 1
    # Step 4: Save updated `stats` dictionary back to `filename`
    save_stats(stats, filename)

def save_stats(stats, filename="stats.txt"):
    """Helper function to write the stats dictionary as plain text lines."""
    with open(filename, "w", encoding="utf-8") as file:
        for key, value in stats.items():
            file.write(f"{key}:{value}\n")

def choose_difficulty():
    """Prompt the user to select Easy, Medium, or Hard mode."""
    # Step 1: Display the question
    while True:
        difficulty = input("What mode do you want to play: Easy, Medium, or Hard?").strip().lower()
    # Step 2: Loop until the user enters a valid mode choice
        if difficulty in ("easy", "medium", "hard"):
            return difficulty
        else:
            print("Invalid choice. Please type easy, medium, or hard.")
    # Step 3: Return the validated difficulty string


def play_again_prompt():
    """Ask the user if they want to play another round ('Yes' or 'No')."""
    # Step 1: Ask the user "Would you like to continue playing? (Yes/No)"
    # Step 2: Validate input so only 'Yes' or 'No' is accepted
    while True:
        answer = input("Would you like to continue playing? (Yes/No): ").strip().lower()
    # Step 3: Return True if 'Yes', False if 'No'
        if answer == "yes":
            return True
        elif answer == "no":
            return False
        print("Invalid input. Please enter 'yes' or 'no'.")


def main():
    """Main entry point that controls the program."""
    # Step 1: Call board.print_welcome() to show the game title
    board.print_welcome()
    
    # Step 2: Call `stats = load_stats()` to retrieve past data from stats.txt
    stats = load_stats()
    
    # Step 3: Start the outer game loop (runs while keep_playing is True)
    #   - Prompt the user to select their preferred difficulty mode.
    keep_playing = True
    while keep_playing:
        difficulty = choose_difficulty()
    
    #   - Load the matching word list for that difficulty and randomly pick a secret word from the words module.
        word_list = words.load_word_bank(difficulty)
        secret_word = words.get_secret_word(word_list)
            
    #   - Run a full round of the game in the game module, tracking whether the player won and how long it took.
        won, elapsed_time = game.play_round(difficulty, secret_word)
        
    #   - Update the player's win, loss, and best time records and save the new data to stats.txt.
    #   - Display the updated lifetime statistics through the board module.
        update_stats(stats, won, elapsed_time)
        board.display_stats(stats)
        
    #   - Ask the player if they want to play again to determine whether to repeat the loop.
        keep_playing = play_again_prompt()
        
    # Step 4: If they player doesn't want to continue playing, ask to reset stats:
    #   - Ask if the user want to reset stats
    #   - If no, keep the stats. If yes, delete past stats and renew stats
    while True:
        reset_answer = input("Would you like to reset your saved stats? (Yes/No): ").strip().lower()
        if reset_answer == "yes":
            stats = reset_stats()
            print("Stats have been reset.")
            break
        elif reset_answer == "no":
            print("Stats kept.")
            break
        else:
            print("Invalid input. Please enter 'Yes' or 'No'.")
            
    # Step 5: Print goodbye message and terminate program
    print("Thanks for playing Wordle! Goodbye!")

if __name__ == "__main__":
    main()
