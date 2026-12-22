# open("myFile.txt", "x")

# --------------------------------------------------------

# file = open("myFile.txt", "w")

# file.write("My name is Mahesh")

# file.close()

# -------------------------------------------------------

# file = open("myFile.txt", "r")

# data = file.read()

# print(data)

# file.close()

# ---------------------------------------------------------

# file = open("myFile.txt", "a")

# file.write("\nI am learning python")

# file.close()

# ---------------------------------------------------

# with open("student.txt", "r") as file:
#     data = file.read()
#     print(data)

# --------------------------------------------------

# open("student.txt", "x")

# file = open("student.txt", "w")

# file.write("My name is Mahesh \nI am learning python \nMy goal is AI Engineer")

# file.close()

# with open("student.txt", "a") as file:

#     file.write("\nI want to become an AI Engineer")

# --------------------------------------------------------

# open("employee.txt", "x")

# file = open("employee.txt", "w")

# file.write("Name: Mahesh \nAge: 25 \nSkill: Python")

# file.close()

# with open("employee.txt", "r") as file:
#     data = file.read()
#     print(data)




with open("employee.txt", "w") as file:
    file.write("Name: Mahesh\nAge: 25\nSkill: Python")

with open("employee.txt", "r") as file:
    data = file.read()
    print(data)


# ----------------------------------------------

# with open("student.txt", "r") as file:
#     data = file.read(5)  # 5 menas only read 5 characters
#     print(data)

