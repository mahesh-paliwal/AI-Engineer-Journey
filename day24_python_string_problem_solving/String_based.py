# name = "Mahesh"
# reverse = name[::-1]

# print("Reverse String:", reverse)

# -----------------------------------------------------

# Assignment 1 – Reverse String

# strings = input("Enter the name: ")
# reverse = strings[::-1]

# print("Reverse Strings:", reverse)

# -----------------------------------------------------------

# Assignment 2 – Palindrome String

# strings = input("Enter word: ").lower()
# original = strings

# reverse = strings[::-1]

# if original == reverse:
#     print("Palindrome String")
# else:
#     print("Not a palindrome Strng")

# -----------------------------------------------------------------

# Assignment 3 – Count Vowels

# strings = input("Enter sentence: ").lower()

# count = 0

# for char in strings:
#     if char in "aeiou":
#         count += 1

# print("Total Vowels:", count)

# -------------------------------------------------------------------

# Assignment 4 – Count Consonants

# strings = input("Enter sentence: ").lower()

# count = 0

# for char in strings:
#     if char.isalpha() and char.lower() not in "aeiou":
#         count += 1

# print("Total Consonants:", count)

# ------------------------------------------------------------------------

# Assignment 5 – Count Words

# strings = input("Enter Sentence: ")
# words = strings.split()
# total = len(words)

# print("Total Words:", total)

# --------------------------------------------------------

# Assignment 6 – Character Frequency

# strings = input("Enter String: ")
# chars = input("Enter Character: ")

# count = 0

# for char in strings:
#     if char == chars:
#         count += 1

# print("Frequency:", count)

# ----------------------------------------------------------

# Assignment 7 – Remove Spaces

# strings = input("Enter Sentence: ")
# word = strings.replace(" ", "")

# print("Output:", word)

# -----------------------------------------------------

# Assignment 8 – Count Uppercase and Lowercase

# strings = input("Enter String: ")

# count_upper = 0
# count_lower = 0

# for char in strings:
#     if char.isalpha() and char.isupper():
#         count_upper += 1
#     elif char.isalpha() and char.islower():
#         count_lower += 1

# print("Uppercase:", count_upper)
# print("Lowercase:", count_lower)

# -------------------------------------------------

# Assignment 9 – Find Duplicate Characters

# strings = input("Enter string: ")

# for char in strings:
#     if strings.count(char) > 1 and char not in strings[:strings.index(char)]:
#         print("Dupliicate Characters:", char)



strings = input("Enter string: ")

duplicates = ""

for char in strings:
    if strings.count(char) > 1 and char not in duplicates:
        print("Duplicate Character:", char)
        duplicates += char

# name = "Mahesh"

# name = "R" + name[1:]

# print(name)
