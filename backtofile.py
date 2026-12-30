# Write a program to back up a file by copying its contents into another file.

file1 = open("demo.txt", "r")

data = file1.read()

file1.close()

file2 = open("backup.txt", "w")

file2.write(data)

file2.close()

print("File backup created successfully")