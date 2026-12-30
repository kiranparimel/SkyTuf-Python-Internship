# Create an Employee class that displays salary details.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee Name:", self.name)
        print("Employee Salary:", self.salary)

e = Employee("Rahul", 25000)

e.display()