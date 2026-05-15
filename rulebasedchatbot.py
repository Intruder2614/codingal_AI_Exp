import re
import random
from colorama import Fore, init

init(autoreset=True)

travel_places = {
    "beaches": ["Goa", "Santorini", "Bora Bora"],
    "mountains": ["Andes", "Mount Fuji", "Alps"],
    "cities": ["London", "Dubai", "Singapore"]
}

fun_lines = [
    "Why did the tourist bring a ladder? To reach new heights!",
    "Why are vacations so smart? Because they always take breaks!",
    "Why did the airplane get promoted? It always went the extra mile!"
]

def clean_text(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def travel_suggestion():
    print(Fore.CYAN + "TripBot: What type of place do you enjoy? Beaches, mountains, or cities?")

    choice = clean_text(input(Fore.YELLOW + "You: "))

    if choice in travel_places:

        place = random.choice(travel_places[choice])

        print(Fore.GREEN + f"TripBot: You may enjoy visiting {place}.")
        print(Fore.CYAN + "TripBot: Does this destination sound good? (yes/no)")

        reply = clean_text(input(Fore.YELLOW + "You: "))

        if reply == "yes":
            print(Fore.GREEN + f"TripBot: Wonderful! Hope you have an amazing trip to {place}.")

        elif reply == "no":
            print(Fore.RED + "TripBot: Alright, let me find another option.")
            travel_suggestion()

        else:
            print(Fore.RED + "TripBot: I couldn't understand that response.")
            travel_suggestion()

    else:
        print(Fore.RED + "TripBot: Please choose beaches, mountains, or cities.")
        travel_suggestion()

def luggage_guide():
    print(Fore.CYAN + "TripBot: Which destination are you planning for?")

    destination = clean_text(input(Fore.YELLOW + "You: "))

    print(Fore.CYAN + "TripBot: How long will your trip be?")

    duration = input(Fore.YELLOW + "You: ")

    print(Fore.GREEN + f"TripBot: Packing ideas for {duration} days in {destination}:")
    print(Fore.GREEN + "- Carry lightweight clothing.")
    print(Fore.GREEN + "- Keep electronic chargers ready.")
    print(Fore.GREEN + "- Bring travel essentials and documents.")
    print(Fore.GREEN + "- Check the weather before departure.")

def random_joke():
    print(Fore.YELLOW + f"TripBot: {random.choice(fun_lines)}")

def help_menu():
    print(Fore.MAGENTA + "\nAvailable Commands:")
    print(Fore.GREEN + "- recommendation")
    print(Fore.GREEN + "- packing")
    print(Fore.GREEN + "- joke")
    print(Fore.GREEN + "- help")
    print(Fore.CYAN + "- exit or bye\n")

def start_chat():
    print(Fore.CYAN + "Hello! Welcome to TripBot.")

    username = input(Fore.YELLOW + "Please enter your name: ")

    print(Fore.GREEN + f"Hi {username}, let's plan something exciting!")

    help_menu()

    while True:

        message = clean_text(input(Fore.YELLOW + f"{username}: "))

        if "recommend" in message or "suggest" in message:
            travel_suggestion()

        elif "pack" in message or "packing" in message:
            luggage_guide()

        elif "joke" in message or "funny" in message:
            random_joke()

        elif "help" in message:
            help_menu()

        elif "bye" in message or "exit" in message:
            print(Fore.CYAN + "TripBot: Goodbye! Have a safe and happy journey.")
            break

        else:
            print(Fore.RED + "TripBot: Sorry, I didn't understand that command.")

if __name__ == "__main__":
    start_chat()