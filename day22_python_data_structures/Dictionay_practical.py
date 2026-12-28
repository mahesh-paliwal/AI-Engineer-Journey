student = {
    "name": "Mahesh",
    "age": 25,
    "marks": 85,
    "city": "Kota"
}

student["skill"] = "Python"
student["age"] = 26
student.pop("city")

for key,value in student.items():
    print(f"{key}: {value}")