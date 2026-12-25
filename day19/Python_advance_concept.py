# numbers = [10, 20, 30, 40]

# for num in numbers:
#     print(num)

# -------------------------------------

# numbers = [10, 20, 30]

# my_iterator = iter(numbers)

# print(next(my_iterator))
# print(next(my_iterator))
# print(next(my_iterator))

# ----------------------------------------

# StopIteration exception

# numbers = [10, 20]

# my_iterator = iter(numbers)

# print(next(my_iterator))
# print(next(my_iterator))
# print(next(my_iterator))

# -------------------------------------------

# fruits = ["Apple", "Mango", "Banana"]

# my_iterator = iter(fruits)

# print(next(my_iterator))
# print(next(my_iterator))
# print(next(my_iterator))

# ---------------------------------------------

# Generators

# def my_generator():
#     yield 10
#     yield 20
#     yield 30

# result = my_generator()

# print(next(result))
# print(next(result))
# print(next(result))

# --------------------------------------

# def number_generator():
#     yield 1
#     yield 2
#     yield 3
#     yield 4
#     yield 5

# result = number_generator()

# print(next(result))
# print(next(result))
# print(next(result))
# print(next(result))
# print(next(result))

# --------------------------------------------

# def demo():
#     print("Hello")
#     yield 10
#     print("Python")
#     yield 20

# result = demo()

# print(next(result))
# print(next(result))

# --------------------------------------------

def number_generator():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

for num in number_generator():
    print(num)