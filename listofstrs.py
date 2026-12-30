# Write a program to append a list of strings to an existing file.

file = open("demo.txt", "a")

words = ["Apple", "Banana", "Mango"]

for word in words:
    file.write(word + "\n")

file.close()

print("Strings added successfully")