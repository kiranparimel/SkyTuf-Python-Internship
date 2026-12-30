# Write a program that validates an email format and raises an exception for invalid ones.

import re

try:
    email = input("Enter your email: ")

    pattern = r'^[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}$'

    if not re.match(pattern, email):
        raise ValueError("Invalid email address")

    print("Valid email address")

except ValueError as e:
    print("Error:", e)