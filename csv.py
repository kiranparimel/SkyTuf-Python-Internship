# Write a program to read a CSV file and display its content in a formatted way.

import csv

file = open("students.csv", "r")

reader = csv.reader(file)

for row in reader:
    print(" | ".join(row))

file.close()