# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             self.is_valid = True
#         else:
#             self.__marks = 0
#             self.is_valid = False
#             print("Invalid Marks!")

#     def get_marks(self):
#         return self.__marks

#     def show_details(self):
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.get_marks()}")

#         if self.get_marks() >= 33:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")

# student1 = Student("Mahesh", 25, 85)

# student1.show_details()

# ------------------------------------------------

# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             self.is_valid = True
#         else:
#             self.__marks = 0
#             self.is_valid = False
#             print("Invalid Marks!")

#     def get_marks(self):
#         return self.__marks

#     def show_details(self):

#         if not self.is_valid:
#             print("Invalid Student Marks")
#             return
    
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.get_marks()}")

#         if self.get_marks() >= 33:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")

# student1 = Student("Mahesh", 25, 85)
# student2 = Student("Rakesh", 24, 28)
# student3 = Student("Krishna", 23, 65)

# students = [student1, student2, student3]

# for student in students:
#     student.show_details()
#     print("------------------------------------")

# --------------------------------------------

# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             self.is_valid = True
#         else:
#             self.__marks = 0
#             self.is_valid = False
#             print("Invalid Marks!")

#     def get_marks(self):
#         return self.__marks

#     def show_details(self):

#         if not self.is_valid:
#             print("Invalid Student Marks")
#             return
    
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.get_marks()}")

#         if self.get_marks() >= 33:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")

# def search_student(students, name):
#     for student in students:
#         if student.name.lower() == name.lower():
#             student.show_details()
#             return

#     print("Student Not Found")

# student1 = Student("Mahesh", 25, 85)
# student2 = Student("Rakesh", 24, 28)
# student3 = Student("Krishna", 23, 65)

# students = [student1, student2, student3]

# name = input("Enter Student Name: ")

# search_student(students, name)

# ----------------------------------------

# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             self.is_valid = True
#         else:
#             self.__marks = 0
#             self.is_valid = False
#             print("Invalid Marks!")

#     def get_marks(self):
#         return self.__marks

#     def update_marks(self, new_marks):
#         if 0 <= new_marks <= 100:
#             self.__marks = new_marks
#             self.is_valid = True
#             print("Marks Updated Successfully")
#         else:
#             print("Invalid Marks")

#     def show_details(self):

#         if not self.is_valid:
#             print("Invalid Student Marks")
#             return
    
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.get_marks()}")

#         if self.get_marks() >= 33:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")

# def update_student_marks(students, name):
#     for student in students:
#         if student.name.lower() == name.lower():

#             new_marks = int(input("Enter New Marks: "))

#             student.update_marks(new_marks)
#             student.show_details()
#             return

#     print("Student Not Found")

# student1 = Student("Mahesh", 25, 85)
# student2 = Student("Rakesh", 24, 28)
# student3 = Student("Krishna", 23, 65)

# students = [student1, student2, student3]

# name = input("Enter Student Name: ")

# update_student_marks(students, name)

# ------------------------------------------

# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             self.is_valid = True
#         else:
#             self.__marks = 0
#             self.is_valid = False
#             print("Invalid Marks!")

#     def get_marks(self):
#         return self.__marks

#     def update_marks(self, new_marks):
#         if 0 <= new_marks <= 100:
#             self.__marks = new_marks
#             self.is_valid = True
#             print("Marks Updated Successfully")
#         else:
#             print("Invalid Marks")

#     def show_details(self):

#         if not self.is_valid:
#             print("Invalid Student Marks")
#             return
    
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.get_marks()}")

#         if self.get_marks() >= 33:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")

# def update_student_marks(students, name):
#     for student in students:
#         if student.name.lower() == name.lower():

#             try:
#                 new_marks = int(input("Enter New Marks: "))
#             except ValueError:
#                 print("Please Enter Valid Number")
#                 return

#             student.update_marks(new_marks)
#             student.show_details()
#             return

#     print("Student Not Found")


# def delete_student(students, name):
#     for student in students:
#         if student.name.lower() == name.lower():
#             students.remove(student)
#             print("Student Deleted Successfully")
#             return

#     print("Student Not Found")


# def show_all_students(students):
#     if not students:
#         print("No Students Found")
#         return

#     for student in students:
#         student.show_details()
#         print("-------------------")

# student1 = Student("Mahesh", 25, 85)
# student2 = Student("Rakesh", 24, 28)
# student3 = Student("Krishna", 23, 65)

# students = [student1, student2, student3]

# name = input("Enter Student Name: ")

# update_student_marks(students, name)

# name = input("Enter Student Name to Delete: ")

# delete_student(students, name)

# print("\nRemaining Students:")
# show_all_students(students)

# ------------------------------------

# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             self.is_valid = True
#         else:
#             self.__marks = 0
#             self.is_valid = False
#             print("Invalid Marks!")

#     def get_marks(self):
#         return self.__marks

#     def update_marks(self, new_marks):
#         if 0 <= new_marks <= 100:
#             self.__marks = new_marks
#             self.is_valid = True
#             print("Marks Updated Successfully")
#         else:
#             print("Invalid Marks")

#     def show_details(self):

#         if not self.is_valid:
#             print("Invalid Student Marks")
#             return
    
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.get_marks()}")

#         if self.get_marks() >= 33:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")

# def calculate_average(students):
#     total = 0
#     count = 0

#     for student in students:
#         if student.is_valid:
#             total += student.get_marks()
#             count += 1

#     if count == 0:
#         print("No Valid Students Found")
#         return

#     average = total / count

#     print(f"Average Marks: {average:.2f}")

# student1 = Student("Mahesh", 25, 85)
# student2 = Student("Rakesh", 24, 28)
# student3 = Student("Krishna", 23, 65)
# student4 = Student("Anil", 20, 150)

# students = [student1, student2, student3, student4]

# calculate_average(students)

# ---------------------------------------

# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             self.is_valid = True
#         else:
#             self.__marks = 0
#             self.is_valid = False
#             print("Invalid Marks!")

#     def get_marks(self):
#         return self.__marks

#     def update_marks(self, new_marks):
#         if 0 <= new_marks <= 100:
#             self.__marks = new_marks
#             self.is_valid = True
#             print("Marks Updated Successfully")
#         else:
#             print("Invalid Marks")

#     def show_details(self):

#         if not self.is_valid:
#             print("Invalid Student Marks")
#             return
    
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.get_marks()}")

#         if self.get_marks() >= 33:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")

# def save_students(students):

#     with open("students.txt", "w") as file:

#         for student in students:

#             if student.is_valid:
#                 file.write(f"Name: {student.name}\n")
#                 file.write(f"Age: {student.age}\n")
#                 file.write(f"Marks: {student.get_marks()}\n")
#                 file.write("-------------------\n")

#     print("Students Data Saved Successfully")

# student1 = Student("Mahesh", 25, 85)
# student2 = Student("Rakesh", 24, 28)
# student3 = Student("Krishna", 23, 65)
# student4 = Student("Anil", 20, 150)

# students = [student1, student2, student3, student4]

# save_students(students)

# ------------------------------------------------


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

def read_students():

    try:
        with open("students.txt", "r") as file:

            data = file.read()

            print("\nStudent Records:")
            print(data)

    except FileNotFoundError:
        print("Students File Not Found!")


student1 = Student("Mahesh", 25, 85)
student2 = Student("Rakesh", 24, 28)
student3 = Student("Krishna", 23, 65)
student4 = Student("Anil", 20, 150)

students = [student1, student2, student3, student4]

read_students()

# --------------------------------------------------------

# class Student:
#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         if 0 <= marks <= 100:
#             self.__marks = marks
#             self.is_valid = True
#         else:
#             self.__marks = 0
#             self.is_valid = False
#             print("Invalid Marks!")

#     def get_marks(self):
#         return self.__marks

#     def update_marks(self, new_marks):
#         if 0 <= new_marks <= 100:
#             self.__marks = new_marks
#             self.is_valid = True
#             print("Marks Updated Successfully")
#         else:
#             print("Invalid Marks")

#     def show_details(self):

#         if not self.is_valid:
#             print("Invalid Student Marks")
#             return
    
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.get_marks()}")

#         if self.get_marks() >= 33:
#             print("Result: Pass")
#         else:
#             print("Result: Fail")

# def delete_student_file(name):

#     try:
#         with open("students.txt", "r") as file:
#             data = file.readlines()

#         updated_data = []
#         found = False

#         i = 0

#         while i < len(data):

#             if data[i].startswith("Name:"):

#                 student_name = data[i].replace("Name:", "").strip()

#                 if student_name.lower() == name.lower():
#                     found = True
#                     i += 4
#                     continue

#             updated_data.append(data[i])
#             i += 1

#         if found:
#             with open("students.txt", "w") as file:
#                 file.writelines(updated_data)

#             print("Student Deleted Successfully")

#         else:
#             print("Student Not Found")

#     except FileNotFoundError:
#         print("Students File Not Found!")


# student1 = Student("Mahesh", 25, 85)
# student2 = Student("Rakesh", 24, 28)
# student3 = Student("Krishna", 23, 65)
# student4 = Student("Anil", 20, 150)

# students = [student1, student2, student3, student4]

# name = input("Enter Student Name to Delete: ")

# delete_student_file(name)



    