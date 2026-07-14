"""
39. Write a Python program that takes an integer as input and counts
down from that number to 0. Use a while loop and if-else statements
to print a message at 0 (e.g., "Blast!").
"""

num = int(input("Enter a number: "))

while num >= 0:
    if num == 0:
        print("Blast!")
    else:
        print(num)
    num = num - 1