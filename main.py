import random

correctGuess = random.randrange(100)
numFound = False

while not numFound:
    user_input = input("enter number between 1-100: ")
    
    try:
        numGuess = int(user_input)
        if numGuess == correctGuess:
            numFound = True
            print("you guessed it!")
        elif numGuess > correctGuess:
            print("you guessed too high")
        elif numGuess < correctGuess:
            print("you guessed too low")
    except ValueError:
        print("you did not enter a number")
