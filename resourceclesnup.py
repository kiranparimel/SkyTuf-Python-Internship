# Write a program to use finally for resource cleanup.

file = None

try:
    file = open("demo.txt", "r")

    print(file.read())

except FileNotFoundError:
    print("File not found")

finally:
    if file is not None:
        file.close()

    print("File closed successfully")