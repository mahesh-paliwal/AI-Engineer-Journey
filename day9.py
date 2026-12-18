# numbers = {10, 20, 30, 20, 10, 40}

# print(numbers)

# -------------------------------------------

# fruits = {"Apple", "Banana", "Mango"}

# print(fruits)
# print(type(fruits))

# ----------------------------------------------

# a = set()

# print(type(a))

# -------------------------------------------------

# numbers = {10, 20, 30}

# print(numbers[0])  # Error

# ----------------------------------------------------

# numbers = {10, 20, 30}

# numbers.add(40)
# numbers.update([50, 60])

# print(numbers)

# -----------------------------------------------------

# a = {1, 2, 3}
# b = {3, 4, 5}

# print(a | b) # Union (|)
# print(a & b) # Intersection (&)
# print(a - b) # Difference (-)

# ---------------------------------------------------------

# numbers = {10, 20, 30, 40, 50}

# print(numbers)
# print(type(numbers))

# num = numbers.add(80)
# print(num)
# print(numbers)
# numbers = {10, 20, 10, 30, 40, 30, 50}

# print(numbers)

# -------------------------------------------------------------

# numbers = {10, 20, 30}

# numbers.add(40)
# print(numbers)

# -------------------------------------------------

# fruits = {"Apple", "Banana", "Mango"}
# fruits.add("Orange")
# fruits.update(["Grapes", "Papaya"])

# print(fruits)

# -------------------------------------------------

# numbers = {10, 20, 30, 40, 50}
# print(hash(10))

# numbers.remove(30)

# print(numbers)

# numbers.discard(100)

# print(numbers)

# -----------------------------------------------

# numbers = {10, 20, 30, 40, 50}
# numbers.pop()

# print(numbers)
# numbers.clear()
# print(numbers)

# --------------------------------------------------

# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7, 8}

# print(a | b)
# print(a & b)
# print(a - b)

numbers = {i for i in range(1, 11)}
print(numbers)

evenNumbers = {i for i in range(1, 21) if i % 2 == 0}
print(evenNumbers)

oddNumbers = {i for i in range(1, 21) if i % 2 != 0}
print(oddNumbers)