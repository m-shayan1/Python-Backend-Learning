# Practicing Python lists (add, remove, sort, loop)

fruits = ["apple", "banana", "mango"]
print("Original list:", fruits)

# Adding items
fruits.append("orange")
fruits.insert(1, "grapes")
print("After adding:", fruits)

# Removing an item
fruits.remove("banana")
print("After removing banana:", fruits)

# Sorting list
fruits.sort()
print("Sorted list:", fruits)

# Looping through list
print("\nMy fruits:")
for fruit in fruits:
    print("-", fruit)
