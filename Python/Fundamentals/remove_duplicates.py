# Remove duplicate values from a list (two ways)

numbers = [1, 2, 2, 3, 4, 4, 4, 5, 1]
print("Original:", numbers)

# Way 1: using a loop (keeps the original order)
unique = []
for n in numbers:
    if n not in unique:
        unique.append(n)
print("Using loop:", unique)

# Way 2: using set (quick, but order is not guaranteed)
print("Using set:", list(set(numbers)))
