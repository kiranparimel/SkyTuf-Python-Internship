def reverse_string(s):
    rev = ""

    for i in s:
        rev = i + rev

    print("Reverse String:", rev)


text = input("Enter a string: ")
reverse_string(text)