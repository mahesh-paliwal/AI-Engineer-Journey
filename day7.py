# students = ["Mahesh", "Rahul", "Amit", "Rohit"]

# print(students)
# print(students[0])
# print(students[2])

# ------------------------------------

# fruits = ["Apple", "Banana", "Mango"]
# fruits.append("Orange")

# print(fruits)

# --------------------------------------

# fruits = ["Apple", "Mango"]
# more_fruits = ["Banana", "Orange"]
# fruits.extend(more_fruits)

# print(fruits)

# --------------------------------------

# students = ["Mahesh", "Rahul", "Amit"]
# students.insert(1, "Suresh")

# print(students)

# ---------------------------------------

# numbers = [10, 20, 30, 40]
# numbers.remove(20)

# print(numbers)

# -------------------------------------------

# numbers = [10, 20, 30, 40, 50]
# result = numbers.pop()

# print(result)
# print(numbers)


# numbers = [10, 20, 30, 40]
# numbers.pop(1)

# print(numbers)

# ---------------------------------------------

# numbers = [10, 20, 30, 40]
# numbers.clear()

# print(numbers)

# numbers = [50, 10, 40, 20, 30]
# numbers.sort()

# print(numbers)


# numbers = [50, 10, 40, 20, 30]
# numbers.sort(reverse=True)

# print(numbers)

# -----------------------------------------------

# numbers = [50, 10, 40, 20, 30]
# numbers.reverse()

# print(numbers)

# -------------------------------------------------

# numbers = [10, 20, 10, 30, 10, 40]

# print(numbers.count(10))

# ---------------------------------------------------

# numbers = [10, 20, 30]
# new_numbers = numbers.copy()
# new_numbers.append(40)

# print(numbers)
# print(new_numbers)

# ------------------------------------------------------

# new_list = [expression for item in iterable if condition]

# Normal

# numbers = []

# for i in range(1, 6):
#     numbers.append(i)

# print(numbers)


# List Comprehension

# numbers = [i for i in range(1, 21)]

# print(numbers)

# Even Numbers List

# numbers = [i for i in range(1, 11) if i % 2 == 0]

# print(numbers)

# ----------------------------------------------------

students = [
    ["Mahesh", 25],
    ["Rahul", 28],
    ["Amit", 22]
]

print(students[0][0])
print(students[1][1])
print(students[2][0])

