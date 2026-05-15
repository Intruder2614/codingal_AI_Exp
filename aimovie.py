import random
from colorama import Fore, Style, init

init(autoreset=True)

movie_library = {
    "action": ["John Wick", "Mad Max: Fury Road", "Extraction"],
    "comedy": ["The Mask", "Free Guy", "Jumanji"],
    "horror": ["The Conjuring", "Insidious", "Smile"],
    "romance": ["The Notebook", "Titanic", "La La Land"],
    "sci-fi": ["Interstellar", "Inception", "The Matrix"]
}

def show_categories():
    print(Fore.CYAN + "\nAvailable Genres:")
    
    for genre in movie_library:
        print(Fore.GREEN + f"- {genre}")

    print()

def recommend_movie():
    print(Fore.CYAN + "MovieBot: Which genre would you like?")

    genre = input(Fore.YELLOW + "You: ").strip().lower()

    if genre in movie_library:

        selected_movie = random.choice(movie_library[genre])

        print(Fore.MAGENTA + f"MovieBot: You should watch '{selected_movie}'!")

    else:
        print(Fore.RED + "MovieBot: Sorry, I don't have recommendations for that genre.")

def chatbot():

    print(Fore.CYAN + "🎬 Welcome to Movie Recommendation Bot 🎬")

    username = input(Fore.YELLOW + "Enter your name: ")

    print(Fore.GREEN + f"Hello {username}, let's find a great movie for you!")

    while True:

        print(Fore.CYAN + "\nOptions: genre, recommend, exit")

        command = input(Fore.YELLOW + "Command: ").strip().lower()

        if command == "genre":
            show_categories()

        elif command == "recommend":
            recommend_movie()

        elif command == "exit":
            print(Fore.CYAN + "MovieBot: Enjoy your movie time. Goodbye!")
            break

        else:
            print(Fore.RED + "MovieBot: Please enter a valid option.")

if __name__ == "__main__":
    chatbot()