# Write a program that uses and & or operators to check multiple conditions.

age = int(input("Enter your age: "))
marks = int(input("Enter your marks: "))

if age >= 18 and marks >= 50:
    print("Eligible")

elif age >= 18 or marks >= 50:
    print("Partially eligible")

else:
    print("Not eligible")