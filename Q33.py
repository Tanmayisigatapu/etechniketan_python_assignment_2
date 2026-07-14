"""
33. Find all the indexes of 'p' in the given string.

s1 = "practice is important to perfectly learn python"

Output should be in a list.
Example Output: [0, 12, 25, 28, 42]
"""

s1 = "practice is important to perfectly learn python"

index_list = []

for i in range(len(s1)):
    if s1[i] == 'p':
        index_list.append(i)

print(index_list)