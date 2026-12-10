# Simple number guessing game using random, while loop and if-else
import random

secret = random.randint(1, 20)
attempts = 0

print("I am thinking of a number between 1 and 20.")

while True:
    guess = int(input("Your guess: "))
    attempts += 1

    if guess < secret:
        print("Too low! Try again.")
    elif guess > secret:
        print("Too high! Try again.")
    else:
        print(f"Correct! You guessed it in {attempts} attempts.")
        break
