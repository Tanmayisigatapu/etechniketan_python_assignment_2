"""
40. Write a Python program that continuously takes a student's marks
(0-100) as input and prints the grade.
"""

print("Welcome to the grade checker program!")

choice = "yes"

while choice == "yes":

    marks = float(input("Enter your marks (0-100): "))

    if marks >= 90:
        print("Your grade is A+")
    elif marks >= 80:
        print("Your grade is A")
    elif marks >= 70:
        print("Your grade is B")
    elif marks >= 60:
        print("Your grade is C")
    elif marks >= 50:
        print("Your grade is D")
    else:
        print("Your grade is Fail")

    choice = input("Do you want to check another grade? (yes/no): ")

print("Thank You")