import random

correctGuess = random.randrange(100)
numFound = False

while not numFound:
  try:
    user_input = input("enter number between 1-100: ")

    numGuess = int(user_input)
    if numGuess == correctGuess:
      numFound = True
      print("you guessed it!🎉🎉")
    elif numGuess > correctGuess:
      numFound = False
      print("you guessed too high!")
    elif numGuess < correctGuess:
      numFound = False
      print("you guessed too low")
  except ValueError:
    numFound = False
    print("you did not enter a number")
