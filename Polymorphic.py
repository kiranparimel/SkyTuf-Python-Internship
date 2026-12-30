# Create a Polymorphic Function That Works with Different Shapes

class Circle:
    def area(self):
        print("Area of circle:", 3.14 * 5 * 5)

class Rectangle:
    def area(self):
        print("Area of rectangle:", 10 * 5)

class Square:
    def area(self):
        print("Area of square:", 5 * 5)

def calculate(shape):
    shape.area()

c = Circle()
r = Rectangle()
s = Square()

calculate(c)
calculate(r)
calculate(s)