import random

correctGuess = random.randrange(100)

user_input = input("enter number between 1-100: ")
numGuess = int(user_input)

try:
    if numGuess == 56:
        print("you guessed it!")
    elif numGuess > 56:
        print("you guessed too high")
    elif numGuess < 56:
        print("you guessed too low")
except ValueError:
   print("you did not enter a number")