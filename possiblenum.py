# Write a program that takes two numbers and handles all possible errors.

try:
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    result = a / b

    print("Division:", result)

except ValueError:
    print("Please enter valid numbers")

except ZeroDivisionError:
    print("Cannot divide by zero")

except Exception as e:
    print("Error:", e)