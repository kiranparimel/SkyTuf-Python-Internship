# Reverse keys and values in a dictionary.

student = {
    "Kiran": 85,
    "Rahul": 78,
    "Amit": 90
}

result = {value: key for key, value in student.items()}

print("Reversed Dictionary:", result)