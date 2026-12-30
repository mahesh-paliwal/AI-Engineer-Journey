# class Employee:
#     def __init__(self, name, age, salary):
#         self.name = name
#         self.age = age
#         self.__salary = salary

#     def show_details(self):
#         print(f"Employee Name: {self.name}")
#         print(f"Employee Age: {self.age}")
#         print(f"Employee Salary: {self.__salary}")

#     def get_salary(self):
#         return self.__salary

# emp1 = Employee("Mahesh", 25, 30000)
# emp1.show_details()

# --------------------------------------------------

# class Employee:
#     def __init__(self, name, age, salary):
#         self.name = name
#         self.age = age
#         self.__salary = salary

#     def show_details(self):
#         print(f"Employee Name: {self.name}")
#         print(f"Employee Age: {self.age}")
#         print(f"Employee Salary: {self.__salary}")

#     def get_salary(self):
#         return self.__salary

# class Developer(Employee):
#     def work(self):
#         print(f"Work: Writting Code")

# class Tester(Employee):
#     def work(self):
#         print(f"Work: Tester Software")

# dev1 = Developer("Mahesh", 25, 30000)
# test1 = Tester("Rakesh", 28, 25000)

# dev1.show_details()
# dev1.work()

# test1.show_details()
# test1.work()

# --------------------------------------------


# class Employee:
#     def __init__(self, name, age, salary):
#         self.name = name
#         self.age = age
#         self.__salary = salary

#     def show_details(self):
#         print(f"Employee Name: {self.name}")
#         print(f"Employee Age: {self.age}")
#         print(f"Employee Salary: {self.__salary}")

#     def get_salary(self):
#         return self.__salary

#     def calculate_bonus(self):
#         pass

# class Developer(Employee):
#     def work(self):
#         print(f"Work: Writting Code")

#     def calculate_bonus(self):
#         return self.get_salary() * 0.10

# class Tester(Employee):
#     def work(self):
#         print(f"Work: Tester Software")

#     def calculate_bonus(self):
#         return self.get_salary() * 0.05

# dev1 = Developer("Mahesh", 25, 30000)
# test1 = Tester("Rakesh", 28, 25000)

# print("Developer Bonus:", dev1.calculate_bonus())
# print("Tester Bonus:", test1.calculate_bonus())

# ---------------------------------------------------------

class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        if salary > 0:
            self.__salary = salary
            self.is_valid = True
        else:
            self.__salary = 0
            self.is_valid = False
            print("Invalid Salary")

    def show_details(self):
        if self.is_valid:
            print(f"Employee Name: {self.name}")
            print(f"Employee Age: {self.age}")
            print(f"Employee Salary: {self.__salary}")
        else:
            print("Employee details cannot be displayed")

    def get_salary(self):
        return self.__salary

    def calculate_bonus(self):
        pass

class Developer(Employee):
    def work(self):
        if self.is_valid:
            print("Work: Writing Code")
        else:
            print("Invalid Employee")

    def calculate_bonus(self):
        if self.is_valid:
            return self.get_salary() * 0.10
        return 0

class Tester(Employee):
    def work(self):
        if self.is_valid:
            print("Work: Tester Software")
        else:
            print("Invalid Employee")

    def calculate_bonus(self):
        if self.is_valid:
            return self.get_salary() * 0.05
        return 0

dev1 = Developer("Mahesh", 25, 30000)
test1 = Tester("Rakesh", 28, -10000)

dev1.show_details()
print("Developer Bonus:", dev1.calculate_bonus())

print("------------------")

test1.show_details()
print("Tester Bonus:", test1.calculate_bonus())