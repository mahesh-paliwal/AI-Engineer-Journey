# class Student:

#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def show_details(self):
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.marks}")

# std1 = Student("Mahesh", 25, 85)
# std2 = Student("Rakesh", 24, 90)

# std1.show_details()
# std2.show_details()

# --------------------------------------------------------------

# class Student:

#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def show_details(self):
#         print(f"Student Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.marks}")

#     def check_result(self):
#         if self.marks >= 33:
#             print(f"{self.name}: Pass")
#         else:
#             print(f"{self.name}: Fail")

# std1 = Student("Mahesh", 25, 85)
# std2 = Student("Rakesh", 24, 25)

# std1.check_result()
# std2.check_result()

# ------------------------------------------------------

# class Student:

#     def __init__(self, name, marks1, marks2, marks3):
#         self.name = name
#         self.marks1 = marks1
#         self.marks2 = marks2
#         self.marks3 = marks3

#     def calculate_average(self):

#         # ---------------python trick-------------------

#         # if all(0 <= marks <= 100 for marks in
#         #     [self.marks1, self.marks2, self.marks3]):

#         # ---------------python trick-------------------

#         if (self.marks1 >= 0 and self.marks1 <= 100 and
#             self.marks2 >= 0 and self.marks2 <= 100 and
#             self.marks3 >= 0 and self.marks3 <= 100):
            
#             average_marks = (self.marks1 + self.marks2 + self.marks3) / 3

#             print(f"{self.name} Average Marks: {average_marks}") 

#         else:
#             print(f"Invalid Marks")

# std1 = Student("Mahesh", 80, 90, 70)
# std2 = Student("Rakesh", 110, 90, 70)

# std1.calculate_average()
# std2.calculate_average()

# ----------------------------------------------------------------

# class Student:

#     def __init__(self, name, age, marks):
#         self.name = name
#         self.age = age
#         self.marks = marks

#     def show_details(self):
#         print(f"Name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Marks: {self.marks}")

#     def check_result(self):
#         if 0 <= self.marks <= 100:
#             if self.marks >= 33:
#                 print(f"Result: Pass")
#             else:
#                 print(f"Result: Fail")
#         else:
#             print("Invalid Marks")

# std1 = Student("Mahesh", 25, 85)
# std2 = Student("Rakesh", 24, 25)

# std1.show_details()
# std1.check_result()

# print("------------------------------")

# std2.show_details()
# std2.check_result()

# -------------------------------------------------

class Student:

    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def validate_marks(self):
        if self.marks >= 0 and self.marks <= 100:
            return True
        else:
            return False

    def show_details(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")

        if self.validate_marks():
            print(f"Marks: {self.marks}")
        else:
            print("Invalid Marks!")

    def check_result(self):
        if self.validate_marks():
            if self.marks >= 33:
                print("Result: Pass")
            else:
                print("Result: Fail")
        else:
            print("Cannot check result. Invalid Marks!")


student1 = Student("Mahesh", 25, 85)
student2 = Student("Rahul", 22, 110)

student1.show_details()
student1.check_result()

print("---------------")

student2.show_details()
student2.check_result()