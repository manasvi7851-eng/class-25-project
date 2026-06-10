class students:
    def __init__(self,name,grade,age,gender):
        self.name = name
        self.grade = grade
        self.age = age
        self.gender = gender
    def display(self):
        print(f"The student's info: {self.name},{self.grade},{self.gender},{self.age}")
student1 = students("Ava",7,13,"Female")
student1.display()
name = input("Enter your name: ")
grade = int(input("Enter your grade: "))
age = int(input("Enter you age: "))
gender = input("Enter your gender: ")
student2= students(name,age,gender,grade)
student2.display()