# def add_numbers(a, b):
#     total = a + b
#     return total

# print("Sum:", add_numbers(10, 20))
# print("Sum:", add_numbers(90, 60))

# -------------------------------------------

# def check_even_odd(a):
#     if a % 2 == 0:
#         return "Even"
#     else:
#         return "Odd"

# print(f"10 is {check_even_odd(10)}")
# print(f"7 is {check_even_odd(7)}")
# print(f"25 is {check_even_odd(25)}")

# ---------------------------------------------

# def find_largest(a, b, c):
#     if a > b and a > c:
#         return a
#     elif b > a and b > c:
#         return b
#     else:
#         return c

# print("Largest Number", find_largest(10, 50, 30))
# print("Largest Number", find_largest(20, 70, 100))

# ---------------------------------------------

# def factorial(a):
#     if a < 0:
#         return "Negative number ka factorial nahi hota."

#     result = 1

#     while a > 0:
#         result *= a
#         a -= 1

#     return result

# print("Factorial:", factorial(5))
# print("Factorial:", factorial(6))
# print("Factorial:", factorial(-3))

# ----------------------------------------------------------

def calculator(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b == 0:
            return "Cannot divided by zero"
        return a / b
    else:
        return "Invalid Operator"

print("Addition:", calculator(20, 10, "+"))
print("Subtraction:", calculator(20, 10, "-"))
print("Multiplication:", calculator(20, 10, "*"))
print("Division:", calculator(50, 10, "/"))
print(calculator(20, 10, "%"))