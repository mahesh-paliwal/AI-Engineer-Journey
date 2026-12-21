# age = "25"

# print(age)
# print(type(age))

# ---------------------------------------

# age = "25"

# age = int(age)

# print(age)
# print(type(age))

# -----------------------------------------------

# a = "85.5"
# b = float(a)

# print(b)
# print(type(b))

# ---------------------------------

# age = 25
# age = str(age)

# print(age)
# print(type(age))

# -----------------------------------------------

# numbers = (10, 20, 30)

# numbers = list(numbers)

# print(numbers)
# print(type(numbers))

# ------------------------------------------------------

# a = "Hello"
# b = bool(a)

# print(b)
# print(type(b))

# -----------------------------------------------------

# numbers = [10, 20, 10, 30, 20]

# numbers = set(numbers)

# print(numbers)
# print(type(numbers))

# ----------------------------------------------------

# a = 10
# b = 0

# print(a / b)

# ZeroDivisionError: division by zero

# --------------------------------------------------

# try:
#     a = 10
#     b = 0

#     print(a / b)

# except:
#     print("Something went wrong")

# -------------------------------------------------

# try:
#     a = 100
#     b = 0

#     print(a / b)

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# -------------------------------------------------

try:
    a = 10
    b = 2

    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")

else:
    print("Code executed successfully")

finally:
    print("Program finished")