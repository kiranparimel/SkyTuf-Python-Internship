# Project 2: Create a Bank Management System.

class BankAccount:

    def __init__(self, name, account_no, balance):
        self.name = name
        self.account_no = account_no
        self.balance = balance

    def deposit(self):
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            self.balance += amount
            print("Money deposited successfully!")
        else:
            print("Enter a valid amount.")

    def withdraw(self):
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Enter a valid amount.")

        elif amount <= self.balance:
            self.balance -= amount
            print("Money withdrawn successfully!")

        else:
            print("Insufficient balance!")

    def check_balance(self):
        print("Available Balance:", self.balance)

    def account_details(self):
        print("\n----- ACCOUNT DETAILS -----")
        print("Name:", self.name)
        print("Account Number:", self.account_no)
        print("Balance:", self.balance)


name = input("Enter account holder name: ")
account_no = input("Enter account number: ")

account = BankAccount(name, account_no, 5000)

while True:
    print("\n----- BANK MANAGEMENT SYSTEM -----")
    print("1. Deposit Money")
    print("2. Withdraw Money")
    print("3. Check Balance")
    print("4. Account Details")
    print("5. Exit")

    choice = input("Enter your choice: ")

    try:
        if choice == "1":
            account.deposit()

        elif choice == "2":
            account.withdraw()

        elif choice == "3":
            account.check_balance()

        elif choice == "4":
            account.account_details()

        elif choice == "5":
            print("Thank you for banking with us!")
            break

        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid amount.")