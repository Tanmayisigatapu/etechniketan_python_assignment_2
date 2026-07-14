"""
41. If the number is divisible by 3 print "Fizz".
If divisible by 5 print "Buzz".
If divisible by both print "FizzBuzz".
Otherwise print the number.
"""

a = int(input("Enter a number: "))

if a % 3 == 0 and a % 5 == 0:
    print("FizzBuzz")
elif a % 3 == 0:
    print("Fizz")
elif a % 5 == 0:
    print("Buzz")
else:
    print(a)