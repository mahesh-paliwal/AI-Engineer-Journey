# a = 10
# b = 3

# print(a + b) #Addition
# print(a - b) #Subtraction
# print(a * b) #Multiplication
# print(a / b) #Division
# print(a // b) #Floor Division
# print(a % b) #Modulus
# print(a ** b) #Exponentiation

# ------------------------------------------------------


# a = 20
# b = 10

# print(a == b)
# print(a != b)
# print(a > b)
# print(a < b)
# print(a >= b)
# print(a <= b)


# ---------------------------------------------------------


# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible for voting")
# else:
#     print("You are not eligible for voting")


# ----------------------------------------------------------


# marks = int(input("Enter your marks: "))

# if marks >= 90:
#     print("Grade: A")
# elif marks >= 75:
#     print("Grade: B")
# elif marks >= 60:
#     print("Grade: C")
# else:
#     print("Grade: D")


# ------------------------------------------------------------


# a = 16
# b = 5

# print(a + b) #Addition
# print(a - b) #Subtraction
# print(a * b) #Multiplication
# print(a / b) #Division


# --------------------------------------------------------------

# number = int(input("Enter a number: "))

# if number % 2 == 0:
#     print(f"{number} is an even number")
# else:
#     print(f"{number} is an odd number")

# --------------------------------------------------------------


num1 = 25
num2 = 50
num3 = 75

# largest = max(num1,num2,num3)

# print("Largest number is:", largest)

if num1 >= num2 and num1 >= num3:
    print("Largest number is:", num1)
elif num2 >= num1 and num2 >= num3:
    print("Largest number is:", num2)
else:
    print("Largest number is:", num3)