# Create a Circle class to find area and circumference.

import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print("Area:", round(math.pi * self.radius ** 2, 2))

    def circumference(self):
        print("Circumference:", round(2 * math.pi * self.radius, 2))

c = Circle(5)

c.area()
c.circumference()