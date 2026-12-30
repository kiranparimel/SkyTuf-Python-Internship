# Write a program to handle division by zero error.

try:
    a = 10
    b = 0

    result = a / b
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero")