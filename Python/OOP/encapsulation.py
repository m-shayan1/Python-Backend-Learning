# Practicing encapsulation with a private attribute (__pin / __balance)

class Wallet:
    def __init__(self, balance):
        self.__balance = balance  # private variable

    def get_balance(self):
        return self.__balance

    def add_money(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            print("Amount must be positive!")


my_wallet = Wallet(500)
print("Current balance:", my_wallet.get_balance())

my_wallet.add_money(250)
print("Updated balance:", my_wallet.get_balance())
