# Write a program to log errors to a file instead of printing them.

import logging

logging.basicConfig(
    filename="error.log",
    level=logging.ERROR,
    format="%(levelname)s: %(message)s"
)

try:
    a = 10
    b = 0

    result = a / b

except Exception as e:
    logging.error(str(e))

print("Error saved in log file")