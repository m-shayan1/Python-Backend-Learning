# Handling ValueError when user types text instead of a number

try:
    age = int(input("Enter your age: "))
    print("Next year you will be:", age + 1)
except ValueError:
    print("Oops! Please enter a valid number, not text.")