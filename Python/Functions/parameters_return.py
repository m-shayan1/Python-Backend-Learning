# Functions with parameters, return values, and default values

def add(a, b):
    return a + b

def multiply(a, b=2):
    return a * b

print("Add 5 + 3 =", add(5, 3))
print("Multiply 4 * 5 =", multiply(4, 5))
print("Multiply with default b=2:", multiply(7))
