# Practicing tuples and sets

# Tuple (cannot be changed after creating)
colors = ("red", "green", "blue")
print("Colors tuple:", colors)
print("First color:", colors[0])

# Tuple unpacking
c1, c2, c3 = colors
print("Unpacked:", c1, c2, c3)

# Set (automatically removes duplicates)
numbers = {1, 2, 2, 3, 4, 4, 5}
print("\nUnique numbers set:", numbers)

numbers.add(6)
print("After adding 6:", numbers)
