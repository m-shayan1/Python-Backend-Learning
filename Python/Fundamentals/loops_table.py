# Practicing for loop and while loop

# 1. Multiplication table using for loop
num = int(input("Enter a number for its table: "))
print(f"\nTable of {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")

# 2. Simple countdown using while loop
print("\nCountdown:")
count = 5
while count > 0:
    print(count)
    count -= 1
print("Done!")
