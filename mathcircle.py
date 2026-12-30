import math

def circle(radius):
    area = math.pi * radius * radius
    print("Area of Circle:", round(area, 2))

def rectangle(length, width):
    area = length * width
    print("Area of Rectangle:", area)

circle(5)
rectangle(10, 5)