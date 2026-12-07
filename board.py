"""
board.py
Module user experience: print welcome, rules regards to each mode, print the board layout turn-by-turn,
a completion timer, and a leaderboard.
"""

import pygame
import random

# Window dimensions
WIDTH = 650
HEIGHT = 800

# RGB color codes
GREEN_TILE = (83, 141, 78)
YELLOW_TILE = (181, 159, 59)
GRAY_TILE = (120, 124, 126)

BACKGROUND = (18, 18, 19)
FOREGROUND = (255, 255, 255)
EMPTY_TILE = (58, 58, 60)
BUTTON_COLOR = (48, 49, 52)
BORDER_COLOR = (100, 100, 100)
ERROR_COLOR = (255, 130, 130)

# Declare the display color codes for the text box: GREEN_TILE, YELLOW_TILE, GRAY_TILE, RESET_COLOR

# GREEN_TILE = "\033[42m"
# YELLOW_TILE = "\033[43m"
# GRAY_TILE = "\033[100m"
# RESET_COLOR = "\033[0m"

#ANSI escape codes

def draw_text(screen, text, x, y, size=24, color=FOREGROUND):
    """Draw centered text at the specified position."""
    font = pygame.font.SysFont("Arial", size)
    text_image = font.render(str(text), True, color)
    text_rect = text_image.get_rect(center=(x, y))
    screen.blit(text_image, text_rect)

def draw_button(screen, text, x, y, width, height,
                color=BUTTON_COLOR):
    """Draw a clickable button and return its rectangle."""
    button = pygame.Rect(x, y, width, height)
    # Highlight the button when the mouse is over it
    if button.collidepoint(pygame.mouse.get_pos()):
        color = (100, 100, 100)
    pygame.draw.rect(
        screen, color, button, border_radius=8
    )
    draw_text(
        screen,
        text,
        button.centerx,
        button.centery,
        22
    )

    return button

def print_welcome(screen):
    """Display the welcome banner when the game starts."""
    
    draw_text(
        screen, "W O R D L E",
        WIDTH // 2, 65, 42
    )

    pygame.draw.line(
        screen,
        BORDER_COLOR,
        (100, 105),
        (550, 105),
        2
    )

def display_main_menu(screen, player_name, message):
    """Display the main menu and player name field."""

    print_welcome(screen)

    draw_text(
        screen, "Enter your player name:",
        WIDTH // 2, 175
    )

    # Draw the player name input box
    name_box = pygame.Rect(150, 205, 350, 50)

    pygame.draw.rect(
        screen, BUTTON_COLOR, name_box,
        border_radius=5
    )

    pygame.draw.rect(
        screen, BORDER_COLOR, name_box, 2,
        border_radius=5
    )

    # Display the player's name inside the box
    draw_text(
        screen,
        player_name,
        name_box.centerx,
        name_box.centery
    )

    # Store the buttons in a dictionary
    buttons = {}

    buttons["new_game"] = draw_button(
        screen, "New Game",
        175, 310, 300, 55, GREEN_TILE
    )
    

    buttons["stats"] = draw_button(
        screen, "My Statistics",
        175, 390, 300, 55
    )

    buttons["rankings"] = draw_button(
        screen, "Player Rankings",
        175, 470, 300, 55
    )

    buttons["quit"] = draw_button(
        screen, "Quit",
        175, 550, 300, 55
    )

    # Display any error messages
    draw_text(
        screen, message,
        WIDTH // 2, 650, 20, ERROR_COLOR
    )

    return buttons

def display_difficulty_menu(screen):
    """Display the three available difficulty levels."""

    print_welcome(screen)

    draw_text(
        screen, "Choose your difficulty",
        WIDTH // 2, 170, 28
    )

    buttons = {}
    buttons["easy"] = draw_button(
        screen, "Easy - 6 attempts",
        150, 240, 350, 60
    )
    buttons["medium"] = draw_button(
        screen, "Medium - 5 attempts",
        150, 330, 350, 60
    )
    buttons["hard"] = draw_button(
        screen, "Hard - 5 attempts",
        150, 420, 350, 60
    )
    buttons["menu"] = draw_button(
        screen, "Main Menu",
        175, 550, 300, 55
    )

    return buttons


def print_game_rules(screen, difficulty, max_tries):
    """Display the rules, number of tries, and color legend for the chosen mode."""

    draw_text(
        screen,
        f"{difficulty.capitalize()} - {max_tries} attempts",
        WIDTH // 2, 85, 23
    )

    if difficulty == "easy" or difficulty == "medium":
        draw_text(
            screen,
            "Green: Correct letter and position",
            WIDTH // 2, 115, 17, GREEN_TILE
        )
        draw_text(
            screen,
            "Yellow: Correct letter, wrong position",
            WIDTH // 2, 140, 17, YELLOW_TILE
        )
    elif difficulty == "hard":
        draw_text(
            screen,
            "Yellow: Correct letter, position unknown",
            WIDTH // 2, 140, 17, YELLOW_TILE
        )
    draw_text(
        screen,
        "Gray: No unmatched occurrence of letter",
        WIDTH // 2, 165, 17
    )
    
def draw_tile(screen, letter, color, row, column):
    """Draw one square Wordle tile."""

    tile_size = 50
    spacing = 6
    # Calculate the location of the tile
    x = 188 + column * (tile_size + spacing)
    y = 210 + row * (tile_size + spacing)
    # Create the tile
    tile = pygame.Rect(
        x, y, tile_size, tile_size
    )
    pygame.draw.rect(screen, color, tile)
    # Draw a border around empty tiles
    if color == BACKGROUND:
        pygame.draw.rect(
            screen, EMPTY_TILE, tile, 2
        )
    # Display the letter inside the tile
    draw_text(
        screen,
        letter.upper(),
        tile.centerx,
        tile.centery,
        30
    )

def display_wordle_tiles(screen, guess, feedback, row):
    """Display the guessed word with Green, Yellow, or Gray tiles."""

    for i in range(len(guess)):

        letter = guess[i]
        status = feedback[i]

        if status == "GREEN":
            color = GREEN_TILE

        elif status == "YELLOW":
            color = YELLOW_TILE

        else:
            color = GRAY_TILE

        draw_tile(screen, letter, color, row, i)

def display_board(screen, board_history, max_tries, current_guess):
    """ Render the full Wordle board showing all previous guesses
    in color plus empty placeholder rows for remaining attempts."""
    # Display previous completed guesses
    for row in range(len(board_history)):
        guess, feedback = board_history[row]
        display_wordle_tiles(
            screen, guess, feedback, row
        )
    # Display remaining rows
    for row in range(len(board_history), max_tries):
        for column in range(5):
            letter = ""
            # Display the current guess as the player types
            if row == len(board_history):
                if column < len(current_guess):
                    letter = current_guess[column]
            draw_tile(
                screen,
                letter,
                BACKGROUND,
                row,
                column
            )

def display_game(screen, player_name, round_data,
                         current_guess, elapsed_time, message):
    """Display win/loss message, secret word, and total time taken."""
    # Step 1: Print victory or game-over message with secret_word
    # Display the title
    draw_text(
        screen, "WORDLE",
        WIDTH // 2, 30, 35
    )
    # Display the player's name
    draw_text(
        screen, f"Player: {player_name}",
        WIDTH // 2, 58, 17
    )
    # Display the game rules
    print_game_rules(
        screen,
        round_data["difficulty"],
        round_data["max_tries"]
    )
    # Display the Wordle board
    display_board(
        screen,
        round_data["board_history"],
        round_data["max_tries"],
        current_guess
    )
    # Display the timer
    draw_text(
        screen,
        f"Time: {elapsed_time:.1f} seconds",
        WIDTH // 2, 565, 20
    )
    # Calculate and display remaining attempts
    remaining = (
        round_data["max_tries"]
        - round_data["attempts_used"]
    )
    draw_text(
        screen,
        f"Attempts remaining: {remaining}",
        WIDTH // 2, 590, 20
    )
    # Display error messages
    draw_text(
        screen,
        message,
        WIDTH // 2, 620, 18, ERROR_COLOR
    )

    buttons = {}
    buttons["submit"] = draw_button(
        screen, "Submit Guess",
        175, 650, 300, 45, GREEN_TILE
    )
    buttons["menu"] = draw_button(
        screen, "Main Menu",
        175, 715, 300, 45
    )

    return buttons

def display_game_results(screen, round_data):
    """Display the results of a completed game."""

    print_welcome(screen)

    # Display a win or loss message
    if round_data["won"]:

        draw_text(
            screen,
            "Congratulations! You won!",
            WIDTH // 2, 175, 30, GREEN_TILE
        )

    else:

        draw_text(
            screen,
            "Game Over!",
            WIDTH // 2, 175, 32, ERROR_COLOR
        )

    # Display the secret word
    word = round_data["target_word"].upper()

    draw_text(
        screen,
        f"Secret word: {word}",
        WIDTH // 2, 240, 26
    )

    # Display the number of attempts used
    draw_text(
        screen,
        f"Attempts used: {round_data['attempts_used']}",
        WIDTH // 2, 290
    )

    # Display the final completion time
    draw_text(
        screen,
        f"Time taken: {round_data['elapsed_time']:.2f} seconds",
        WIDTH // 2, 340
    )

    # Display options for the player's next action
    buttons = {}

    buttons["again"] = draw_button(
        screen, "Play Again",
        175, 410, 300, 55, GREEN_TILE
    )

    buttons["stats"] = draw_button(
        screen, "My Statistics",
        175, 480, 300, 55
    )

    buttons["menu"] = draw_button(
        screen, "Main Menu",
        175, 550, 300, 55
    )
    
    buttons["log_out"] = draw_button(
        screen, "Log out",
        175, 620, 300, 55
    )

    return buttons


def display_stats(screen, player_name, stats):
    """Display statistics for an individual player."""

    print_welcome(screen)

    draw_text(
        screen,
        f"{player_name}'s Statistics",
        WIDTH // 2, 155, 30
    )

    total_games = stats["games_played"]
    total_wins = stats["wins"]

    # Calculate win percentage
    if total_games > 0:

        win_percentage = (
            total_wins / total_games * 100
        )

    else:

        win_percentage = 0

    # Retrieve the fastest winning time
    if stats["best_time"] is None:

        best_time = "Not yet recorded"

    else:

        best_time = f"{stats['best_time']:.2f} seconds"

    # Store the statistics in a list
    statistics = [
        f"Games played: {total_games}",
        f"Wins: {total_wins}",
        f"Losses: {stats['losses']}",
        f"Win percentage: {win_percentage:.1f}%",
        f"Fastest win: {best_time}"
    ]

    # Display each statistic
    for i in range(len(statistics)):

        draw_text(
            screen,
            statistics[i],
            WIDTH // 2,
            230 + i * 60,
            25
        )

    buttons = {}

    buttons["reset"] = draw_button(
        screen, "Reset My Statistics",
        175, 570, 300, 55
    )

    buttons["menu"] = draw_button(
        screen, "Main Menu",
        175, 650, 300, 55
    )

    return buttons

def display_rankings(screen, rankings, page):
    """Display the player leaderboard, ten players per page."""

    print_welcome(screen)

    draw_text(
        screen,
        "Player Rankings",
        WIDTH // 2, 155, 30
    )

    # Define the column headings
    headings = [
        "Rank", "Player", "Wins", "Win %", "Best Time"
    ]

    # Define the horizontal positions of the columns
    positions = [60, 195, 320, 420, 550]

    # Display the column headings
    for i in range(len(headings)):

        draw_text(
            screen,
            headings[i],
            positions[i],
            215,
            19
        )

    # Determine which players appear on this page
    start = page * 10
    end = min(start + 10, len(rankings))

    if len(rankings) == 0:

        draw_text(
            screen,
            "No completed games yet.",
            WIDTH // 2, 350
        )

    # Display each ranked player
    for i in range(start, end):

        name, stats = rankings[i]

        # Calculate the player's win percentage
        if stats["games_played"] > 0:

            percentage = (
                stats["wins"]
                / stats["games_played"] * 100
            )

        else:

            percentage = 0

        # Determine the player's fastest winning time
        if stats["best_time"] is None:

            best_time = "N/A"

        else:

            best_time = f"{stats['best_time']:.2f}s"

        # Store the values for this row
        values = [
            str(i + 1),
            name,
            str(stats["wins"]),
            f"{percentage:.1f}%",
            best_time
        ]

        # Display each column
        for column in range(len(values)):

            draw_text(
                screen,
                values[column],
                positions[column],
                260 + (i - start) * 36,
                18
            )

    buttons = {}

    # Display Previous if an earlier page exists
    if page > 0:

        buttons["previous"] = draw_button(
            screen, "Previous",
            100, 640, 180, 45
        )

    # Display Next if more players remain
    if end < len(rankings):

        buttons["next"] = draw_button(
            screen, "Next",
            370, 640, 180, 45
        )

    buttons["menu"] = draw_button(
        screen, "Main Menu",
        175, 715, 300, 45
    )

    return buttons


def display_confirmation(screen, question):
    """Display a confirmation screen with Yes and No buttons."""

    print_welcome(screen)

    draw_text(
        screen,
        question,
        WIDTH // 2, 280, 23
    )

    buttons = {}

    buttons["yes"] = draw_button(
        screen, "Yes",
        120, 350, 180, 55
    )

    buttons["no"] = draw_button(
        screen, "No",
        350, 350, 180, 55
    )

    return buttons

def log_out():
    player_name = ""
    current_guess = ""
    round_data = None
    message = "Logged out successfully."
    state = "menu"

    return "menu", "", None, "", None, ""

def create_confetti(count=90):

    colors = [
        (255, 82, 82),
        (255, 215, 64),
        (105, 240, 174),
        (68, 138, 255),
        (224, 64, 251),
        (255, 255, 255),
    ]
    particles = []
    for _ in range(count):
        from_left = random.choice([True, False])
        x = 0 if from_left else WIDTH
        y = random.randint(250, 500)
        vx = random.uniform(2.5, 7.5) if from_left else random.uniform(-7.5, -2.5)
        vy = random.uniform(-9.0, -3.0)
        particles.append({
            "x": x,
            "y": y,
            "vx": vx,
            "vy": vy,
            "size": random.randint(6, 11),
            "color": random.choice(colors),
        })
    return particles


def update_and_draw_confetti(screen, particles):
    for p in particles:
        p["x"] += p["vx"]
        p["y"] += p["vy"]
        p["vy"] += 0.25  
        pygame.draw.rect(
            screen, p["color"], (int(p["x"]), int(p["y"]), p["size"], p["size"])
        )