# Practicing basic variables and data types in Python

name = "Ali"          # string
age = 21              # int
height = 5.9          # float
is_learning = True    # boolean

print("Name:", name, "-> type:", type(name))
print("Age:", age, "-> type:", type(age))
print("Height:", height, "-> type:", type(height))
print("Learning Python:", is_learning, "-> type:", type(is_learning))

# Type casting example
num_text = "50"
num_int = int(num_text)
print("After converting to int:", num_int + 10)
