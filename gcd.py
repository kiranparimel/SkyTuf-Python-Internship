def gcd(a, b):
    while b != 0:
        temp = b
        b = a % b
        a = temp

    print("GCD:", a)


num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

gcd(num1, num2)