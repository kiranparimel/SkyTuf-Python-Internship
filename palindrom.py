def palindrome(s):
    rev = ""

    for i in s:
        rev = i + rev

    if s == rev:
        print("Palindrome")
    else:
        print("Not Palindrome")


word = input("Enter a word: ")
palindrome(word)