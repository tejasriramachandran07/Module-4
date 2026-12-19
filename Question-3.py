d = {'banana': 'yellow', 'apple': 'red', 'grape': 'purple', 'cherry': 'crimson'}
print("Original:", d)
by_keys = dict(sorted(d.items()))
print("Sorted by keys:", by_keys)
by_values = dict(sorted(d.items(), key=lambda item: item[1]))
print("Sorted by values:", by_values)
