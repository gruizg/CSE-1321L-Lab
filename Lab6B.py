# Geshlee Ruiz
# 1321L Lab 6
# Fall 2025

import random

secretNum = random.randint(1, 100)

print("Guess the number I am thinking!")
guessed = False

while not guessed:
    userGuess = int(input("Enter any number between 1 and 100: "))

    if userGuess == secretNum:
        print(f"Correct! I was thinking of {secretNum}")
        guessed = True
    elif userGuess > secretNum:
        print("Too high!")
    else:
        print("Too low!")
