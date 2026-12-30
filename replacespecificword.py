# Write a program to replace a specific word in a file and save changes.

file = open("demo.txt", "r")

data = file.read()

file.close()

old_word = input("Enter old word: ")
new_word = input("Enter new word: ")

data = data.replace(old_word, new_word)

file = open("demo.txt", "w")

file.write(data)

file.close()

print("Word replaced successfully")