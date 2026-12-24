# Catching multiple exceptions in a safe division program

try:
    a = float(input("Enter number 1: "))
    b = float(input("Enter number 2: "))
    print("Answer:", a / b)
except ValueError:
    print("Please enter numbers only.")
except ZeroDivisionError:
    print("Cannot divide by 0.")
except Exception as e:
    print("Something else went wrong:", e)
else:
    print("Calculation succeeded with no errors!")