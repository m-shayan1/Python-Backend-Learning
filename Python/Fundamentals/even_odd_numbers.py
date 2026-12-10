# Check if a number is even or odd, and count evens/odds from 1 to N

num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

limit = int(input("\nCount even and odd numbers from 1 to: "))
even_count = 0
odd_count = 0

for i in range(1, limit + 1):
    if i % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers:", even_count)
print("Odd numbers:", odd_count)
