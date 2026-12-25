# Handling IndexError and KeyError

fruits = ["apple", "banana", "mango"]
prices = {"apple": 200, "banana": 120}

try:
    index = int(input("Enter fruit index (0-2): "))
    fruit = fruits[index]
    print("You picked:", fruit)
    print("Price:", prices[fruit])
except IndexError:
    print("That index does not exist in the list.")
except KeyError as e:
    print("Price not found for", e)
except ValueError:
    print("Please enter a number.")