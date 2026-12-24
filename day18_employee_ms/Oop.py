# from abc import ABC, abstractmethod

# class Employee(ABC):

#     def __init__(self, name, salary):
#         self.name = name
#         self.__salary = salary

#     def show_details(self):
#         print(f"Employee Nmae: {self.name}")
#         print(f"Salary: {self.__salary}")

#     @abstractmethod
#     def calculate_bonus(self):
#         pass

# class Developer(Employee):

#     def calculate_bonus(self):
#         return self._Employee__salary * 0.10

# class Manager(Employee):

#     def calculate_bonus(self):
#         return self._Employee__salary * 0.20

# -----------------------------------------------------------

# Assignment 1 – Encapsulation

# class Employee:

#     def __init__(self, name, salary):
#         self.name = name
#         self.__salary = salary

#     def show_details(self):
#         print(f"Employee Name: {self.name}")
#         print(f"Salary: {self.__salary}")

#     def get_salary(self):
#         return self.__salary



# employee1 = Employee("Mahesh", 30000)

# employee1.show_details()

# print("Salary:", employee1.get_salary())

# ---------------------------------------------------

# Assignment 2: Inheritance

# class Employee():
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def show_details(self):
#         print(f"Employee Name: {self.name}")
#         print(f"Salary: {self.salary}")
#         print(f"Programming Language: {self.programming_language}")

# class Developer(Employee):

#     def __init__(self, name, salary, programming_language):
#         super().__init__(name, salary)
#         self.programming_language = programming_language

# employee1 = Developer("Mahesh", 30000, "Python")

# employee1.show_details()

# -----------------------------------------------------------------

# Assignment 3: Polymorphism

# class Employee():
#     def __init__(self, name, salary):
#         self.name = name
#         self.__salary = salary

#     def show_details(self):
#         print(f"Employee Name: {self.name}")
#         print(f"Salary: {self.__salary}")

#     def get_salary(self):
#         return self.__salary

# class Developer(Employee):

#     def calculate_bonus(self):
#         return self.get_salary() * 0.10

# class Manager(Employee):

#     def calculate_bonus(self):
#         return self.get_salary() * 0.20

# dev1 = Developer("Mahesh", 30000)
# mgr1 = Manager("Rakesh", 30000)

# print("Developer Bonus:", dev1.calculate_bonus())
# print("Manager Bonus:", mgr1.calculate_bonus())

# -------------------------------------------------------------

# Assignment 4: Abstraction

from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary

    def show_details(self):
        print(f"Employee Name: {self.name}")
        print(f"Salary: {self.__salary}")

    def get_salary(self):
        return self.__salary

    @abstractmethod
    def calculate_bonus(self):
        pass

class Developer(Employee):

    def calculate_bonus(self):
        return self.get_salary() * 0.10

class Manager(Employee):

    def calculate_bonus(self):
        return self.get_salary() * 0.20

dev1 = Developer("Mahesh", 30000)
mgr1 = Manager("Rakesh", 30000)

print("Developer Bonus:", dev1.calculate_bonus())
print("Manager Bonus:", mgr1.calculate_bonus())