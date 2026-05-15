import random
from colorama import init, Fore, Style

init(autoreset=True)

def show_board(grid):
    print()

    def paint(value):
        if value == "X":
            return Fore.RED + value + Style.RESET_ALL
        elif value == "O":
            return Fore.BLUE + value + Style.RESET_ALL
        else:
            return Fore.YELLOW + value + Style.RESET_ALL

    print(f" {paint(grid[0])} | {paint(grid[1])} | {paint(grid[2])}")
    print(Fore.CYAN + "---+---+---")
    print(f" {paint(grid[3])} | {paint(grid[4])} | {paint(grid[5])}")
    print(Fore.CYAN + "---+---+---")
    print(f" {paint(grid[6])} | {paint(grid[7])} | {paint(grid[8])}")
    print()

def choose_symbol():
    option = ""

    while option not in ["X", "O"]:
        option = input(Fore.GREEN + "Choose your symbol (X/O): ").upper()

    if option == "X":
        return "X", "O"

    return "O", "X"

def user_turn(grid, mark):
    choice = -1

    while choice not in range(1, 10) or not grid[choice - 1].isdigit():

        try:
            choice = int(input(Fore.YELLOW + "Pick a position (1-9): "))

            if choice not in range(1, 10) or not grid[choice - 1].isdigit():
                print(Fore.RED + "That spot is unavailable.")

        except ValueError:
            print(Fore.RED + "Enter a valid number from 1 to 9.")

    grid[choice - 1] = mark

def computer_turn(grid, bot_mark, human_mark):

    for position in range(9):

        if grid[position].isdigit():

            temp = grid.copy()
            temp[position] = bot_mark

            if winner(temp, bot_mark):
                grid[position] = bot_mark
                return

    for position in range(9):

        if grid[position].isdigit():

            temp = grid.copy()
            temp[position] = human_mark

            if winner(temp, human_mark):
                grid[position] = bot_mark
                return

    free_slots = [i for i in range(9) if grid[i].isdigit()]

    selected = random.choice(free_slots)

    grid[selected] = bot_mark

def winner(grid, mark):

    patterns = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for pattern in patterns:

        if grid[pattern[0]] == grid[pattern[1]] == grid[pattern[2]] == mark:
            return True

    return False

def board_complete(grid):
    return all(not item.isdigit() for item in grid)

def play_game():

    print(Fore.CYAN + "Welcome to Tic Tac Toe!")

    username = input(Fore.GREEN + "Enter your name: ")

    while True:

        grid = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

        human, bot = choose_symbol()

        current_turn = "Player"

        active = True

        while active:

            show_board(grid)

            if current_turn == "Player":

                user_turn(grid, human)

                if winner(grid, human):

                    show_board(grid)

                    print(Fore.GREEN + f"Great job {username}, you won!")

                    active = False

                elif board_complete(grid):

                    show_board(grid)

                    print(Fore.YELLOW + "The match ended in a draw!")

                    break

                else:
                    current_turn = "Computer"

            else:

                computer_turn(grid, bot, human)

                if winner(grid, bot):

                    show_board(grid)

                    print(Fore.RED + "Computer wins this round!")

                    active = False

                elif board_complete(grid):

                    show_board(grid)

                    print(Fore.YELLOW + "The match ended in a draw!")

                    break

                else:
                    current_turn = "Player"

        again = input(Fore.CYAN + "Would you like to play again? (yes/no): ").lower()

        if again != "yes":
            print(Fore.MAGENTA + "Thanks for playing Tic Tac Toe!")
            break

if __name__ == "__main__":
    play_game()