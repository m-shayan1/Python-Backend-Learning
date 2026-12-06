# Simple beginner calculator program

print("--- Simple Calculator ---")
num1 = float(input("Enter first number: "))
operator = input("Choose operation (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    if num2 == 0:
        print("Cannot divide by zero!")
    else:
        print("Result:", num1 / num2)
else:
    print("Invalid operator!")
