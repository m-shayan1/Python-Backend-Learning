# Simple Bank Account class to practice OOP methods

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough balance!")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")

    def check_balance(self):
        print(f"{self.owner}'s Balance: {self.balance}")


acc = BankAccount("Ali", 1000)
acc.check_balance()
acc.deposit(500)
acc.withdraw(300)
acc.withdraw(2000)