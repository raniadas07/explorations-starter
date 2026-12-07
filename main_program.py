"""
main_program.py
Manages the difficulty selection menu, coordinates other modules, and maintains the game loop (including the "Play again?" Yes/No prompt).
"""

# import functions from words.py, game.py, và board.py

import pygame
import sys
import words
import game
import board

STATS_FILE = "stats.txt"

def load_stats(filename=STATS_FILE):
    """Create a fresh stats file with default values and return the dictionary."""
    players = {}
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if line == "":
                    continue
                values = line.split(",")
                if len(values) != 5:
                    raise ValueError("Invalid statistics format")
                name = values[0]
                games_played = int(values[1])
                wins = int(values[2])
                losses = int(values[3])
                if values[4] == "None":
                    best_time = None
                else:
                    best_time = float(values[4])
                players[name] = {
                    "games_played": games_played,
                    "wins": wins,
                    "losses": losses,
                    "best_time": best_time
                }

    except FileNotFoundError:
        return {}

    return players

def save_stats(players, filename=STATS_FILE):
    """Save all players' statistics to a text file."""
    with open(filename, "w", encoding="utf-8") as file:
        for name, stats in players.items():
            games_played = stats["games_played"]
            wins = stats["wins"]
            losses = stats["losses"]
            best_time = stats["best_time"]

            file.write(
                f"{name},{games_played},{wins},"
                f"{losses},{best_time}\n"
            )

def create_player(players, name):
    """Create a new player or retrieve an existing player."""

    name = name.strip()
    if name == "":
        return None
    if "," in name or "\n" in name or "\r" in name:
        return None

    # Check whether this player already exists
    for existing_name in players:
        if existing_name.lower() == name.lower():
            return existing_name

    # Initialize a new player's statistics
    players[name] = {
        "games_played": 0,
        "wins": 0,
        "losses": 0,
        "best_time": None
    }

    save_stats(players)

    return name

def update_stats(players, name, won, elapsed_time):
    """Update stats after a round and save them to stats.txt."""
    # Retrieve the current player's statistics
    stats = players[name]
    # Step 1: Increase games played by 1
    stats["games_played"] += 1
    # Step 2: Update statistics if the player won
    if won:
        stats["wins"] += 1
        if stats["best_time"] is None or elapsed_time < stats["best_time"]:
            stats["best_time"] = elapsed_time
    # Step 3: Update statistics if the player lost
    else:
        stats["losses"] += 1
    # Step 4: Save all players' statistics
    save_stats(players)
    
def reset_stats(players, name):
    """Reset the selected player's saved statistics to zero."""

    players[name] = {
        "games_played": 0,
        "wins": 0,
        "losses": 0,
        "best_time": None
    }

    save_stats(players)

def ranking_key(player):
    """Determine the ranking order of players."""

    name, stats = player
    if stats["games_played"] > 0:
        win_percentage = (
            stats["wins"] / stats["games_played"] * 100
        )
    else:
        win_percentage = 0

    if stats["best_time"] is None:
        best_time = float("inf")
    else:
        best_time = stats["best_time"]

    return (
        -stats["wins"],
        -win_percentage,
        best_time,
        name.lower()
    )

def get_rankings(players):
    """Return a sorted list of players."""

    completed_players = []
    for name, stats in players.items():
        if stats["games_played"] > 0:
            completed_players.append((name, stats))
            
    rankings = sorted(
        completed_players,
        key=ranking_key
    )

    return rankings


def start_new_game(difficulty):
    """Select a secret word and initialize a new round."""

    word_list = words.load_word_bank(difficulty)
    secret_word = words.get_secret_word(word_list)
    round_data = game.play_round(
        difficulty, secret_word
    )

    return round_data

def process_guess(round_data, current_guess,
                  players, current_player):
    """Process a guess and save statistics if the game ends."""

    error = game.submit_guess(
        round_data, current_guess
    )
    if error is not None:
        return current_guess, error, "game"

    # Clear the guess after a valid submission
    current_guess = ""
    # Check whether the round has ended
    if round_data["finished"]:
        update_stats(
            players,
            current_player,
            round_data["won"],
            round_data["elapsed_time"]
        )

        return current_guess, "", "results"

    return current_guess, "", "game"

def get_clicked_button(buttons, position):
    """Determine which button the player clicked."""
    for name, rectangle in buttons.items():
        if rectangle.collidepoint(position):
            return name

    return None
        
def main():

    # Initialize Pygame
    pygame.init()
    # Create the graphical window
    screen = pygame.display.set_mode(
        (board.WIDTH, board.HEIGHT)
    )
    pygame.display.set_caption("Wordle")
    # Control the frame rate
    clock = pygame.time.Clock()
    # Load existing player statistics
    try:
        players = load_stats()
    except (ValueError, IndexError):
        print("The statistics file has an incorrect format.")
        print("Please back up stats.txt and restart the game.")
        pygame.quit()
        return

    # Initialize program variables
    running = True
    current_screen = "menu"
    player_name = ""
    current_player = None
    current_guess = ""
    round_data = None
    message = ""
    ranking_page = 0
    confetti = []

    # Main Pygame event loop
    while running:

        # Clear the window before drawing
        screen.fill(board.BACKGROUND)
        # Draw the current screen
        if current_screen == "menu":
            buttons = board.display_main_menu(
                screen, player_name, message
            )
        elif current_screen == "difficulty":
            buttons = board.display_difficulty_menu(
                screen
            )
        elif current_screen == "game":
            elapsed_time = game.get_elapsed_time(
                round_data
            )
            buttons = board.display_game(
                screen,
                current_player,
                round_data,
                current_guess,
                elapsed_time,
                message
            )

        elif current_screen == "results":
            buttons = board.display_game_results(
                screen, round_data
            )
            if confetti:
                board.update_and_draw_confetti(screen, confetti)
        elif current_screen == "stats":
            buttons = board.display_stats(
                screen,
                current_player,
                players[current_player]
            )
        elif current_screen == "rankings":
            rankings = get_rankings(players)
            buttons = board.display_rankings(
                screen, rankings, ranking_page
            )
        elif current_screen == "confirm_reset":
            buttons = board.display_confirmation(
                screen,
                "Reset all your personal statistics?"
            )
        elif current_screen == "confirm_leave":

            buttons = board.display_confirmation(
                screen,
                "Leave this unfinished game?"
            )

        # Update the graphical display
        pygame.display.flip()
        # Check for keyboard and mouse events
        for event in pygame.event.get():
            # Close the game when the window is closed
            if event.type == pygame.QUIT:
                running = False
                break
            # Handle keyboard input
            elif event.type == pygame.KEYDOWN:
                # Player name entry
                if current_screen == "menu":
                    if event.key == pygame.K_BACKSPACE:
                        player_name = player_name[:-1]
                    elif event.key == pygame.K_RETURN:
                        selected_player = create_player(
                            players, player_name
                        )
                        if selected_player is None:
                            message = "Please enter a valid name."
                        else:
                            current_player = selected_player
                            player_name = current_player
                            message = ""
                            current_screen = "difficulty"

                            break
                    elif (
                        event.unicode
                        and len(player_name) < 16
                        and (
                            event.unicode.isalnum()
                            or event.unicode == " "
                        )
                    ):
                        player_name += event.unicode
                        message = ""
                # Wordle guess entry
                elif current_screen == "game":
                    if event.key == pygame.K_BACKSPACE:
                        current_guess = current_guess[:-1]
                        message = ""
                    elif event.key == pygame.K_RETURN:
                        current_guess, message, current_screen = (
                            process_guess(
                                round_data,
                                current_guess,
                                players,
                                current_player
                            )
                        )
                        if current_screen == "results" and round_data["won"]:
                            confetti = board.create_confetti()
                        
                        break

                    elif event.key == pygame.K_ESCAPE:
                        current_screen = "confirm_leave"
                        break
                    elif (
                        event.unicode
                        and event.unicode.isalpha()
                        and event.unicode.isascii()
                        and len(current_guess) < 5
                    ):
                        current_guess += event.unicode.upper()

                        message = ""
            # Handle mouse clicks
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button != 1:
                    continue
                clicked = get_clicked_button(
                    buttons, event.pos
                )

                if clicked is None:
                    continue

                # MAIN MENU
                if current_screen == "menu":
                    if clicked == "new_game":
                        selected_player = create_player(
                            players, player_name
                        )
                        if selected_player is None:
                            message = "Please enter a valid name."
                        else:
                            current_player = selected_player
                            player_name = current_player
                            message = ""
                            current_screen = "difficulty"
                    elif clicked == "stats":
                        selected_player = create_player(
                            players, player_name
                        )
                        if selected_player is None:
                            message = "Please enter a valid name."
                        else:
                            current_player = selected_player
                            player_name = current_player
                            message = ""
                            current_screen = "stats"
                    elif clicked == "rankings":
                        ranking_page = 0
                        current_screen = "rankings"
                    elif clicked == "quit":
                        running = False
                # DIFFICULTY SELECTION
                elif current_screen == "difficulty":
                    if clicked in ["easy", "medium", "hard"]:
                        round_data = start_new_game(clicked)
                        current_guess = ""
                        message = ""
                        current_screen = "game"
                    elif clicked == "menu":
                        current_screen = "menu"
                # GAMEPLAY
                elif current_screen == "game":
                    if clicked == "submit":
                        current_guess, message, current_screen = (
                            process_guess(
                                round_data,
                                current_guess,
                                players,
                                current_player
                            )
                        )

                    elif clicked == "menu":
                        current_screen = "confirm_leave"
                # GAME RESULTS
                elif current_screen == "results":
                    if clicked == "again":
                        current_screen = "difficulty"
                    elif clicked == "stats":
                        current_screen = "stats"
                    elif clicked == "menu":
                        current_screen = "menu"
                    elif clicked == "log_out":
                        (
                            current_screen,
                            player_name,
                            current_player,
                            current_guess,
                            round_data,
                            message,
                        ) = board.log_out()
                        
                # PERSONAL STATISTICS
                elif current_screen == "stats":
                    if clicked == "reset":
                        current_screen = "confirm_reset"
                    elif clicked == "menu":
                        current_screen = "menu"
                # PLAYER RANKINGS
                elif current_screen == "rankings":
                    if clicked == "previous":
                        ranking_page -= 1
                    elif clicked == "next":
                        ranking_page += 1
                    elif clicked == "menu":
                        current_screen = "menu"
                # RESET STATISTICS CONFIRMATION
                elif current_screen == "confirm_reset":
                    if clicked == "yes":
                        reset_stats(
                            players, current_player
                        )
                        current_screen = "stats"
                    elif clicked == "no":
                        current_screen = "stats"
                # LEAVE GAME CONFIRMATION
                elif current_screen == "confirm_leave":
                    if clicked == "yes":
                        round_data = None
                        current_guess = ""
                        message = ""
                        current_screen = "menu"
                    elif clicked == "no":
                        current_screen = "game"
                # Redraw before processing another click
                break

        # Limit the game to 60 frames per second
        clock.tick(60)
    # Close Pygame when the main loop ends
    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()