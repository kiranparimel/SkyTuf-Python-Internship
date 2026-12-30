# Create a Bank System with SavingsAccount and CurrentAccount Classes
class SavingsAccount:
    def __init__(self, balance):
        self.balance = balance

    def show_balance(self):
        print("Savings Account Balance:", self.balance)

class CurrentAccount:
    def __init__(self, balance):
        self.balance = balance

    def show_balance(self):
        print("Current Account Balance:", self.balance)

s = SavingsAccount(10000)
c = CurrentAccount(20000)

s.show_balance()
c.show_balance()