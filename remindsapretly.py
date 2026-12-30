# Divide two numbers and print the quotient and remainder separately.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if b != 0:
    quotient = a // b
    remainder = a % b

    print("Quotient:", quotient)
    print("Remainder:", remainder)
else:
    print("Cannot divide by zero")