"""
38. Given a Python dictionary d and a list of keys keys_to_remove,
remove all specified keys from d and print the resulting dictionary.

d = {'name': 'Kelly', 'age': 25, 'salary': 8000, 'city': 'New york'}

keys_to_remove = ['name', 'salary']

Output:
{'age': 25, 'city': 'New york'}
"""

d = {'name': 'Kelly', 'age': 25, 'salary': 8000, 'city': 'New york'}

keys_to_remove = ['name', 'salary']

for key in keys_to_remove:
    del d[key]

print(d)