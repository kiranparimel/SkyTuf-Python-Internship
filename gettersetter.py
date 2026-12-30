# Create a Class with Private Attributes and Getter/Setter Methods
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def get_name(self):
        return self.__name

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        self.__marks = marks

s = Student("Kiran", 75)

print("Name:", s.get_name())
print("Old Marks:", s.get_marks())

s.set_marks(90)

print("Updated Marks:", s.get_marks())