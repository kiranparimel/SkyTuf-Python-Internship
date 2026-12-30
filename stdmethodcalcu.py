# Create a Student class with a method to calculate average marks.

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        avg = sum(self.marks) / len(self.marks)
        print("Student Name:", self.name)
        print("Average Marks:", avg)

s = Student("Kiran", [80, 75, 90])

s.average()