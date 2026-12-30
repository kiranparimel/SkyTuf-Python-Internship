# Write a program to write 5 user-entered sentences to a file.

file = open("sentences.txt", "w")

for i in range(5):
    sentence = input("Enter a sentence: ")
    file.write(sentence + "\n")

file.close()

print("Sentences saved successfully")