# Find the key with the maximum value in a dictionary.

marks = {
    "Kiran": 85,
    "Rahul": 78,
    "Amit": 95
}

highest = max(marks, key=marks.get)

print("Highest Marks:", highest)
print("Marks:", marks[highest])