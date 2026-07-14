"""
34. Given a list of strings, write a Python program that counts how many strings in the list
have a length greater than 2 and are palindromes. Use slicing to perform the palindrome
check. A palindrome is a string that reads the same forwards and backwards, for example,
"aba" or "1991".
"""

strings = ["aba", "abc", "121", "hello", "1991", "aa", "xyz"]

count = 0

for i in strings:
    if len(i) > 2 and i == i[::-1]:
        count = count + 1

print("Number of palindromes:", count)