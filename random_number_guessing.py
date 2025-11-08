import random
number=random.randint(1,10)
while True:
    guess=int(input("Enter a number between 1 to 10:"))
    if guess==number:
        print("you win!")
        break
    elif guess<number:
        print("too low")
    else:
        print("too high")