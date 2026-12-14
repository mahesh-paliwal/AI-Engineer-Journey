# def hello():
#     print("Hello")
# hello()

# -----------------------------------------------------------------


# def greet(name):
#     print("Hello", name)

# greet("harish")
# greet("Ramesh")

# ---------------------------------------------------------------------

# def add(a, b):
#     print(a + b)

# add(10, 20)
# add(30, 40)


# ----------------------------------------------------------------------

# def add(a, b):
#     return a + b

# result = add(10, 20)

# print(result)


# ----------------------------------------------------------------------


# def square(number):
#     return number * number

# result = square(5)

# print(result)
# print(result + 10)


# ----------------------------------------------------------------------


# def welcome():
#     print("Welcome to Python")

# welcome()

# ----------------------------------------------------------------------

# square = lambda number: number * number

# print(square(5))

# ----------------------------------------------------------------------

# def employee():
#     name = "Anil"
#     age = 25

#     print("Name:", name)
#     print("Age:", age)

# employee()

# ----------------------------------------------------------------------

# def largest(a,b,c):
#     if a > b and a > c:
#         return a
#     elif b > a and b > c:
#         return b
#     else:
#         return c

# result = largest(50, 25, 40)
# print(result)

# ------------------------------------------------------------------------------

# def largest(a, b, c):
#     return max(a, b, c)

# print(largest(50, 25, 40))


# ------------------------------------------------------------------------------

def check_number(a):
    if a % 2 == 0:
        return "Even"
    else:
        return "Odd"

result = check_number(10)
print(result)
result = check_number(15)
print(result)