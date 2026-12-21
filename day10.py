# student = {
#     "name": "Mahesh",
#     "age": 25,
#     "skills": "Python" 
# }

# print(student)
# print(student["name"])
# print(student["age"])

# ---------------------------------------------

# student = {
#     "name": "Mahesh",
#     "age": 25
# }

# # Add new key
# student["city"] = "Kota"

# # Update existing key
# student["age"] = 26

# print(student)

# -------------------------------------------------

# student = {
#     "name": "Mahesh",
#     "age": 25,
#     "city": "Kota"
# }

# student.pop("age")

# print(student)

# ---------------------------------------------------

# student = {
#     "name": "Mahesh",
#     "age": 25,
#     "skill": "Python"
# }

# print(student.keys())
# print(student.values())
# print(student.items())

# ----------------------------------------------------

# students = {
#     "student1": {
#         "name": "Mahesh",
#         "age": 25
#     },
#     "student2": {
#         "name": "Rakesh",
#         "age": 26
#     }
# }

# print(students["student1"]["name"])

# -----------------------------------------------------

# {key: value for item in iterable}

squares = {x: x**2 for x in range(1, 6)}

print(squares)

# -------------------------------------------------------