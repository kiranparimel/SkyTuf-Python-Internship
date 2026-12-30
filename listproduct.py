# Create a Shop class with a method to add and list products.

class Shop:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(product, "added successfully")

    def list_products(self):
        print("Available Products:")
        for product in self.products:
            print(product)

s = Shop()

s.add_product("Laptop")
s.add_product("Mobile")
s.add_product("Keyboard")

s.list_products()