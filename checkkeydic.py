# Check if a key exists in a dictionary.

student = {
    "Name": "Kiran",
    "Age": 21,
    "Course": "BCA"
}

key = input("Enter a key: ")

if key in student:
    print("Key exists in dictionary")
else:
    print("Key does not exist")