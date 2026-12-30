# Create a Car class with attributes like brand, model, and speed, and methods to accelerate/brake.

class Car:
    def __init__(self, brand, model, speed):
        self.brand = brand
        self.model = model
        self.speed = speed

    def accelerate(self):
        self.speed += 20
        print("Speed after acceleration:", self.speed)

    def brake(self):
        self.speed -= 10
        print("Speed after braking:", self.speed)

c = Car("Toyota", "Fortuner", 50)

print("Brand:", c.brand)
print("Model:", c.model)
c.accelerate()
c.brake()