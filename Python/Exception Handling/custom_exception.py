# Practicing raising a custom exception

class AgeTooSmallError(Exception):
    pass

def check_age(age):
    if age < 18:
        raise AgeTooSmallError("You must be at least 18 years old.")
    print("Access granted! Welcome.")

try:
    user_age = int(input("Enter your age: "))
    check_age(user_age)
except AgeTooSmallError as err:
    print("Custom Error:", err)
except ValueError:
    print("Please enter a number.")
