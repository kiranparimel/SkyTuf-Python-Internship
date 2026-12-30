# Write a program to handle IndexError when accessing a list.

numbers = [10, 20, 30, 40, 50]

try:
    index = int(input("Enter index number: "))

    print("Element:", numbers[index])

except IndexError:
    print("Index is out of range")

except ValueError:
    print("Please enter a valid index")