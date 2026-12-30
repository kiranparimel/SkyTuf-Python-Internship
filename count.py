# Write a program to count the number of lines in a file.

file = open("demo.txt", "r")

lines = file.readlines()

print("Total Lines:", len(lines))

file.close()