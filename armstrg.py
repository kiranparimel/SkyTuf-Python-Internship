def armstrong(num):
    temp = num
    total = 0

    digits = len(str(num))

    while temp > 0:
        rem = temp % 10
        total = total + rem ** digits
        temp = temp // 10

    if total == num:
        print("Armstrong Number")
    else:
        print("Not Armstrong Number")


n = int(input("Enter a number: "))
armstrong(n)