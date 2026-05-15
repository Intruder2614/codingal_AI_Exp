print("Hello! I am AI Bot. What's your name? : ")

name = input()

print(f"Nice to meet you, {name}!")

print("How are you feeling today? (good/bad) : ")
mood = input().lower()

if mood == "good":
    print("That's awesome! Keep smiling and enjoy your day.")
elif mood == "bad":
    print("I'm sorry you're feeling bad. Remember, every day is a new beginning.")
else:
    print("Thanks for sharing your feelings with me.")

print(f"It was great talking with you, {name}. See you again!")