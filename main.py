# Task 12: Student Management System
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks
    
    def update_marks(self, new_marks):
        self.marks = new_marks
        return f"Marks updated for {self.name}"
    
    def display_details(self):
        return f"Name: {self.name}, Age: {self.age}, Marks: {self.marks}"

class StudentManager:
    def __init__(self):
        self.students = []
    
    def add_student(self, name, age, marks):
        student = Student(name, age, marks)
        self.students.append(student)
        return f"Student {name} added successfully"
    
    def update_student_marks(self, name, new_marks):
        for student in self.students:
            if student.name == name:
                return student.update_marks(new_marks)
        return "Student not found"
    
    def display_all_students(self):
        return [student.display_details() for student in self.students]

print("=== Task 12: Student Management ===")
manager = StudentManager()
manager.add_student("John", 20, 85)
manager.add_student("Emma", 22, 92)
print(manager.update_student_marks("John", 90))
for details in manager.display_all_students():
    print(details)
print()