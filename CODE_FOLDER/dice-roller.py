import random

print("\n+--------------------------+")
print("|WELCOME TO DICE ROLLER GAME|")
print("+--------------------------+")

print("\n+----------------------------------+")
print("|1| IF YOUR ANSWER IS YES ENTER (y)|")
print("------------------------------------")
print("|2| IF THE ANSWER IS NO ENTER (n)  |")
print("------------------------------------")
print("|3|       TO EXIT ENTER (x)        |")
print("+----------------------------------+")

while True:
    input1 = input("Do you want to roll the dice(y/n/x): ").strip().lower()
    if input1 == "y":
        num = random.randint(1,6), random.randint(1,6)
        print(num)
    elif input1 == "n":
        print("DICE IS NOT READY TO ROLL")
    elif input1 == "x":
        print("THANK YOU!")
        break
    else:
        print("Invalid Ouput!")