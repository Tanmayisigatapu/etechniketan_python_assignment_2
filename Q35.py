"""
35. Write a Python program that produces a list of all words with length greater than or equal
to 4 and starts with 'w' or 'W' from a string. NOTE: Keep only unique words.

Example:
s1 = "How much wood would a woodchuck chuck if a Woodcutter could chuck wood to
build a wooden house to woo his wife"

Output:
['wood', 'would', 'woodchuck', 'Woodcutter', 'wooden', 'wife']
"""

s1 = "How much wood would a woodchuck chuck if a Woodcutter could chuck wood to build a wooden house to woo his wife"

words = s1.split()

result = []

for word in words:
    if len(word) >= 4 and (word[0] == 'w' or word[0] == 'W'):
        if word not in result:
            result.append(word)

print(result)