# Create a BankAccount class with deposit and withdraw methods.

class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient balance")

    def show_balance(self):
        print("Total Balance:", self.balance)

b = BankAccount(5000)

b.deposit(2000)
b.withdraw(1000)
b.show_balance()