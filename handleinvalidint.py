# Write a program to handle invalid integer input.

try:
    num = int(input("Enter a number: "))

    print("Number:", num)

except ValueError:
    print("Please enter a valid integer")