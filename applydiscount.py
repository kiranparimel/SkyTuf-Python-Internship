# Create a Laptop class with a method to apply discounts on price.

class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

    def discount(self, amount):
        self.price = self.price - amount
        print("Brand:", self.brand)
        print("Price after discount:", self.price)

l = Laptop("HP", 50000)

l.discount(5000)