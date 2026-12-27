# AXIOM AI Student Management System

# Parent Class
class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_person(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Child Class
class Student(Person):

    def __init__(self, name, age, course, marks):
        super().__init__(name, age)
        self.course = course
        self.__marks = marks

    def show_details(self):
        self.show_person()
        print("Course:", self.course)
        print("Marks:", self.__marks)

    def update_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks Updated!")
        else:
            print("Invalid Marks!")

    def result(self):
        if self.__marks >= 40:
            print("Result: PASS")
        else:
            print("Result: FAIL")


# Main Program
students = []

while True:

    print("\n===== AXIOM STUDENT MANAGEMENT =====")
    print("1. Add Student")
    print("2. Show Students")
    print("3. Update Marks")
    print("4. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))

        student = Student(name, age, course, marks)
        students.append(student)

        print("Student Added Successfully!")

    elif choice == "2":

        if not students:
            print("No Student Records Found!")

        for student in students:
            print("\n----------------")
            student.show_details()
            student.result()

    elif choice == "3":

        name = input("Enter Student Name: ")
        found = False

        for student in students:
            if student.name.lower() == name.lower():
                marks = float(input("Enter New Marks: "))
                student.update_marks(marks)
                found = True
                break

        if not found:
            print("Student Not Found!")

    elif choice == "4":

        print("Thank You for Using AXIOM AI!")
        break

    else:
        print("Invalid Choice!")