# Simple interest calculator

principal = float(input("Enter principal amount: "))
rate = float(input("Enter yearly interest rate (%): "))
years = float(input("Enter number of years: "))

interest = (principal * rate * years) / 100
total = principal + interest

print("Simple Interest:", round(interest, 2))
print("Total Amount:", round(total, 2))
