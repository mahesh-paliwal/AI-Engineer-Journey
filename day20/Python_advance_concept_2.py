# *args

# def add_numbers(*args):
#     print(args)

# add_numbers(10, 20, 30, 40)

# ---------------------------------------------------

# def add_numbers(*args):

#     total = 0

#     for num in args:
#         total += num

#     return total

# print(add_numbers(10, 20, 30))
# print(add_numbers(10, 20, 30, 40, 50))

# -------------------------------------------------

# **kwargs

# def employee_details(**kwargs):
#     print(kwargs)

# employee_details(name="Mahesh", age=25, skill="Python")

# ------------------------------------------------------

# def employee_details(**kwargs):

#     for key,value in kwargs.items():
#         print(f"{key}: {value}")

# employee_details(
#     name="Mahesh",
#     age=25,
#     skill="Python",
#     city="Kota"
# )

# ----------------------------------------

# def calculate_sum(*args):

#     total = 0

#     for num in args:
#         total += num

#     print(total)

# calculate_sum(10, 20, 30)
# calculate_sum(10, 20, 30, 40, 50)

# -------------------------------------------

# def student_details(**kwargs):

#     for key,value in kwargs.items():
#         print(f"{key}: {value}")

# student_details(
#     name = "Mahesh",
#     age = 25,
#     skill = "Python",
#     city = "Kota"
# )

# --------------------------------------------------

# Lambda Function

# square = lambda x: x * x

# print(square(5))

# ---------------------------------------------

# addition = lambda a, b: a + b

# print(addition(10, 20))

# ----------------------------------------------

# Decorators

# def my_decorator(func):
#     def wrapper():
#         print("Function start")
#         func()
#         print("Function end")

#     return wrapper

# @my_decorator
# def hello():
#     print("Hello Python")

# hello()

# --------------------------------------

def my_decorator(func):
    def wrapper():
        print("Welcome to Python")
        func()
        
    return wrapper

@my_decorator
def hey():
    print("Learning AI Engineering")
    

hey()