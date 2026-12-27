# ATM withdrawal practice using a custom exception

class InsufficientBalanceError(Exception):
    pass

balance = 5000

def withdraw(amount):
    global balance
    if amount <= 0:
        raise ValueError("Amount must be positive.")
    if amount > balance:
        raise InsufficientBalanceError(f"You only have {balance} in your account.")
    balance -= amount
    return balance

try:
    amount = int(input("Enter amount to withdraw: "))
    remaining = withdraw(amount)
    print("Withdrawal successful. Remaining balance:", remaining)
except InsufficientBalanceError as e:
    print("Error:", e)
except ValueError as e:
    print("Error:", e)
finally:
    print("Thank you for using the ATM.")
