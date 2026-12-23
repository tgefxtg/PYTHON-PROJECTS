#importing library
import random
from rich.console import Console
from rich.table import Table

# running the number btw 1 to 100
answer = random.randint(1, 100)

num = 5
add = answer+num
sub = answer-num
console = Console()
while True:
    table = Table(title = "OPTIONS")
    table.add_column("OPTIONS")
    table.add_column("KEYS")
    table.add_row("If you want to see the answer", "PRESS R")
    table.add_row("If you want to exit from this game","PRESS X")
    console.print(table)
    # asking user about guess the number
    guess_the_number = input("Guess your number: ").strip().lower()

    if guess_the_number == "r":
        print(f"HERE IS YOUR ANSWER:{answer}")
        continue
    elif guess_the_number == "x":
        print("EXIT!")
        break
    try:
        guess = int(guess_the_number)

        if sub <= guess< answer:
            print("VERY CLOSE BUT LOW")
        elif answer< guess <= add:
            print("VERY CLOSE BUT HIGH")
        elif guess > answer:
            print("TOO HIGH")
        elif guess < answer:
            print("TOO LOW")
        elif guess == answer:
            print("CONGRATULATIONS, YOU GOT IT!")
            break
    except ValueError:
        print("INVALID INPUT! Enter a number, R, or X.")

