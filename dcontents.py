# Write a program to read a file and display its contents.

file = open("demo.txt", "r")

data = file.read()

print("File Contents:")
print(data)

file.close()