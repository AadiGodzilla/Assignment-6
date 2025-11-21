import random

secret = random.randint(1, 20)
found = False

attempts = 0

while attempts < 5:
    try:
        num = int(input("Guess a number: "))

        if num > secret:
            print("Too high!")
            attempts += 1
        elif num < secret:
            print("Too low!")
            attempts += 1
        else:
            found = True
            print("Correct!")
            break
    except ValueError:
        print("Input Must be of integer typear")


if not found:
    print("All tries exhausted, Correct Answer:", secret)