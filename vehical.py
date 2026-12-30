# Create a Class Hierarchy for Vehicle, Car and ElectricCar

class Vehicle:
    def show_vehicle(self):
        print("This is a vehicle")

class Car(Vehicle):
    def show_car(self):
        print("This is a car")

class ElectricCar(Car):
    def show_type(self):
        print("This is an electric car")

e = ElectricCar()

e.show_vehicle()
e.show_car()
e.show_type()