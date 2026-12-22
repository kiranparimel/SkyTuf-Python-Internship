def prime(num):
    count = 0

    for i in range(1, num + 1):
        if num % i == 0:
            count = count + 1

    if count == 2:
        print("Prime Number")
    else:
        print("Not Prime Number")


n = int(input("Enter a number: "))
prime(n)