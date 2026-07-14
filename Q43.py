"""
43. Write a Python program to create a Simple Coin Toss Game.
"""

import random

print("Welcome to the Simple Coin Toss Game!")

choice = "yes"

while choice == "yes":

    guess = input("Guess heads or tails: ")

    while guess != "heads" and guess != "tails":
        print("Invalid input!")
        guess = input("Guess heads or tails: ")

    toss = random.choice(["heads", "tails"])

    print("Coin shows:", toss)

    if guess == toss:
        print("You guessed it right!")
    else:
        print("Wrong guess!")

    choice = input("Do you want to play again? (yes/no): ")

print("Thanks for playing!")