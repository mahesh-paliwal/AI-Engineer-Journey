# num = 10

# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")

# -----------------------------------------

# num = 12345
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# print(reverse)

# --------------------------------------------

# Assignment 1 – Reverse a Number

# numbers = int(input("Enter number: "))
# reverse = 0

# while numbers > 0:
#     digit = numbers % 10
#     reverse = reverse * 10 + digit
#     numbers = numbers // 10

# print("Reverse Number:", reverse)

# ---------------------------------------

# Assignment 2 – Palindrome Number

# numbers = int(input("Enter number: "))

# original = numbers
# reverse = 0

# while numbers > 0:
#     digit = numbers % 10
#     reverse = reverse * 10 + digit
#     numbers = numbers // 10

# if original == reverse:
#     print("Palindrome Number")
# else:
#     print("Not a Palindrome Number")




# numbers = int(input("Enter number: "))

# reverse = int(str(numbers)[::-1])

# if numbers == reverse:
#     print("Palindrome Number")
# else:
#     print("Not Palindrome")


# -----------------------------------------------

# Assignment 3 – Count Digits


# numbers = int(input("Enter number: "))
# count = 0

# if numbers == 0:
#     count = 1
# else:
#     while numbers > 0:
#         count += 1
#         numbers = numbers // 10

# print("Total Digits:", count)

# ---------------------------------------------

# Assignment 4 – Sum of Digits

# numbers = int(input("Enter number: "))

# total = 0

# while numbers > 0:
#     digit = numbers % 10
#     total += digit
#     numbers = numbers // 10

# print("Sum of Digits:", total)

# -----------------------------------------------

# Assignment 5 – Factorial Number

# numbers = int(input("Enter number: "))

# factorial = 1

# while numbers > 0:
#     factorial *= numbers
#     numbers -= 1

# print("Factorial:", factorial)





numbers = int(input("Enter number: "))

factorial = 1



if numbers < 0:
    print("Negative number ka factorial nahi hota.")

else:
    while numbers > 0:
        factorial *= numbers
        numbers -= 1

    print("Factorial:", factorial)
