# Keep asking until the user enters a valid number

while True:
    try:
        age = int(input("Enter your age: "))
        if age <= 0:
            print("Age must be greater than 0.")
            continue
        break
    except ValueError:
        print("That is not a number. Please try again.")

print("Thanks! Your age is", age)