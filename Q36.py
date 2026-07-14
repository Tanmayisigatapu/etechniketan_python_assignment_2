"""
36. WAP that reads a single string from user and outputs a dictionary showing how many
times each character appears in the string.

Example:
s1 = "google.com"

Output:
{'g': 2, 'o': 3, 'l': 1, 'e': 1, '.': 1, 'c': 1, 'm': 1}
"""

s1 = input("Enter a string: ")

count = {}

for ch in s1:
    if ch in count:
        count[ch] = count[ch] + 1
    else:
        count[ch] = 1

print(count)