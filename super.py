# Demonstrate the Use of super() in Inheritance
class Parent:
    def show(self):
        print("This is parent class")

class Child(Parent):
    def show(self):
        super().show()
        print("This is child class")

c = Child()

c.show()