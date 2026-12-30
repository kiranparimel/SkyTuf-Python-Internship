# Write a program to open a file and handle the "file not found" error.

try:
    file = open("demo.txt", "r")

    print(file.read())

    file.close()

except FileNotFoundError:
    print("File not found")