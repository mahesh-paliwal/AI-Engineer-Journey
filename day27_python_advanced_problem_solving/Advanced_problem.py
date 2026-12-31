# numbers = int(input("Enter number: "))

# if numbers <= 1:
#     print("Not Prime Number")
# else:
#     for num in range(2, numbers):
#         if numbers % num == 0:
#             print("Not Prime Number")
#             break
#     else:
#         print("Prime Number")

# -------------------------------------------

# terms = int(input("Enter terms: "))

# if terms <= 0:
#     print("Invalid Terms")

# else:
#     a = 0
#     b = 1

# for i in range(terms):
#     print(a, end=" ")

#     c = a + b
#     a = b
#     b = c

# -------------------------------------------


# numbers = [10, 50, 20, 80, 30, 80, 60]

# unique_numbers = list(set(numbers))
# unique_numbers.sort(reverse=True)

# if len(unique_numbers) >= 2:
#     print("Second Largest:", unique_numbers[1])
# else:
#     print("Second Largest Number Not Found")

# ---------------------------------------------------

# numbers = [10, 20, 10, 30, 20, 10, 40]

# frequency = {}

# for num in numbers:
#     if num in frequency:
#         frequency[num] += 1
#     else:
#         frequency[num] = 1

# print(frequency)

# ----------------------------------------

# numbers = [10, 20, 10, 30, 20, 40, 30]

# unique_numbers = list(set(numbers))

# unique_numbers.sort()

# print(unique_numbers)

# ---------------------------------------------

# numbers = [10, 20, 10, 30, 20, 40, 30]

# unique_numbers = []

# for num in numbers:
#     if num not in unique_numbers:
#         unique_numbers.append(num)

# print(unique_numbers)