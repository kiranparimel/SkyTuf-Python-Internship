# Write a program to read a file and print only lines containing a specific word.

file = open("demo.txt", "r")

word = input("Enter a word to search: ")

for line in file:
    if word in line:
        print(line.strip())

file.close()