# Create Teacher and Student Classes to Show Inheritance
class Teacher:
    def teacher_info(self):
        print("Teacher teaches students")

class Student(Teacher):
    def student_info(self):
        print("Student studies in college")

s = Student()

s.teacher_info()
s.student_info()