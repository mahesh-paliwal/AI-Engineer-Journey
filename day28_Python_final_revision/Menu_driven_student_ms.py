
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age

        if 0 <= marks <= 100:
            self.__marks = marks
            self.is_valid = True
        else:
            self.__marks = 0
            self.is_valid = False
            print("Invalid Marks!")

    def get_marks(self):
        return self.__marks

    def update_marks(self, new_marks):
        if 0 <= new_marks <= 100:
            self.__marks = new_marks
            self.is_valid = True
            print("Marks Updated Successfully")
        else:
            print("Invalid Marks")

    def show_details(self):
        if not self.is_valid:
            print("Invalid Student Marks")
            return

        print(f"Student Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Marks: {self.get_marks()}")

        if self.get_marks() >= 33:
            print("Result: Pass")
        else:
            print("Result: Fail")


# 1. Add Student
def add_student(students):
    name = input("Enter Student Name: ")

    try:
        age = int(input("Enter Student Age: "))

        if age <= 0:
            print("Invalid Age")
            return
        
        marks = int(input("Enter Student Marks: "))
    except ValueError:
        print("Please Enter Valid Number")
        return

    student = Student(name, age, marks)

    if student.is_valid:
        students.append(student)
        print("Student Added Successfully")


# 2. Show All Students
def show_all_students(students):
    if not students:
        print("No Students Found")
        return

    for student in students:
        student.show_details()
        print("-------------------")


# 3. Search Student
def search_student(students, name):
    for student in students:
        if student.name.lower() == name.lower():
            student.show_details()
            return

    print("Student Not Found")


# 4. Update Student Marks
def update_student_marks(students, name):
    for student in students:
        if student.name.lower() == name.lower():

            try:
                new_marks = int(input("Enter New Marks: "))
            except ValueError:
                print("Please Enter Valid Number")
                return

            student.update_marks(new_marks)
            student.show_details()
            return

    print("Student Not Found")


# 5. Delete Student
def delete_student(students, name):
    for student in students:
        if student.name.lower() == name.lower():
            students.remove(student)
            print("Student Deleted Successfully")
            return

    print("Student Not Found")


# 6. Calculate Average
def calculate_average(students):
    total = 0
    count = 0

    for student in students:
        if student.is_valid:
            total += student.get_marks()
            count += 1

    if count == 0:
        print("No Valid Students Found")
        return

    average = total / count
    print(f"Average Marks: {average:.2f}")


# 7. Save Students
def save_students(students):
    with open("students2.txt", "w") as file:

        for student in students:
            if student.is_valid:
                file.write(f"Name: {student.name}\n")
                file.write(f"Age: {student.age}\n")
                file.write(f"Marks: {student.get_marks()}\n")
                file.write("-------------------\n")

    print("Students Data Saved Successfully")


# 8. Read Students
def read_students():
    try:
        with open("students2.txt", "r") as file:
            data = file.read()

            if data:
                print("\nStudent Records:")
                print(data)
            else:
                print("No Student Data Found")

    except FileNotFoundError:
        print("Students File Not Found!")


# Main Menu
students = []

while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Show All Students")
    print("3. Search Student")
    print("4. Update Student Marks")
    print("5. Delete Student")
    print("6. Calculate Average")
    print("7. Save Students")
    print("8. Read Students")
    print("9. Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        show_all_students(students)

    elif choice == "3":
        name = input("Enter Student Name: ")
        search_student(students, name)

    elif choice == "4":
        name = input("Enter Student Name: ")
        update_student_marks(students, name)

    elif choice == "5":
        name = input("Enter Student Name: ")
        delete_student(students, name)

    elif choice == "6":
        calculate_average(students)

    elif choice == "7":
        save_students(students)

    elif choice == "8":
        read_students()

    elif choice == "9":
        print("Thank You! Program Closed.")
        break

    else:
        print("Invalid Choice")
