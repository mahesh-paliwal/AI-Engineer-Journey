# class Student:
#     name = "Mahesh"
#     age = 25

# student1 = Student()

# print(student1.name)
# print(student1.age)

# -------------------------------------------------------

# class Student:
#     name = "Mahesh"
#     age = 25

# student1 = Student()
# student2 = Student()

# print(student1.name)
# print(student1.age)
# print(student2.name)
# print(student2.age)

# --------------------------------------------------------

# class Employee:
#     name = "Mahesh"
#     salary= 30000

# employee1 =Employee()

# print(employee1.name)
# print(employee1.salary)

# ------------------------------------------------------

# class Student:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# student1 = Student("Mahesh", 28)
# student2 = Student("Anil", 24)

# print(student1.name)
# print(student1.age)

# print(student2.name)
# print(student2.age)

# ------------------------------------------

# class Employee:

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

# employee1 = Employee("Mahesh", 30000)
# employee2 = Employee("Rakesh", 40000)

# print(employee1.name)
# print(employee1.salary)

# print(employee2.name)
# print(employee2.salary)

# -----------------------------------------

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def introduce(self):
#         print(f"My name is {self.name}")
#         print(f"My age is {self.age}")

# student1 = Student("Mahesh", 25)
# student1.introduce()

# --------------------------------------------

# class Employee:

#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def show_details(self):
#         print(f"My name is {self.name}")
#         print(f"My salary is {self.salary}")

# employee1 = Employee("Mahesh", 15000)

# employee1.show_details()

# ------------------------------------------------

# class Employee:
#     company = "Google"

#     @classmethod
#     def show_company(cls):
#         print(cls.company)

# Employee.show_company()

# -------------------------------------------------

# class Employee:
#     company = "TCS"

#     @classmethod
#     def show_company(cls):
#         print(cls.company)

# Employee.show_company()

# --------------------------------------------------

# class Calculator:

#     @staticmethod
#     def add(a, b):
#         print(a + b)

# Calculator.add(20, 30)

# -----------------------------------------------------------

class Calculator:

    @staticmethod
    def multiply(a, b):
        print(a * b)

Calculator.multiply(4, 6)


