def count_vowels(s):
    count = 0

    for i in s:
        if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u':
            count = count + 1
        elif i == 'A' or i == 'E' or i == 'I' or i == 'O' or i == 'U':
            count = count + 1

    print("Total Vowels:", count)


text = input("Enter a string: ")
count_vowels(text)