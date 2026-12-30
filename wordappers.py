# Write a program to count how many times each word appears in a file.

file = open("demo.txt", "r")

data = file.read()

words = data.split()

for word in set(words):
    print(word, ":", words.count(word))

file.close()