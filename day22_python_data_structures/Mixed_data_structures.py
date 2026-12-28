student = {
    "name": "Mahesh",
    "skills": ["Python", "Java", "Python", "SQL"],
    "marks": (80, 90, 70),
    "subjects": {"Python", "Java", "SQL"}
}

print("Name: ", student["name"])

total_element = len(student["skills"])
print("Total Skills:", total_element)

python_count = student["skills"].count("Python")
print("Python Count:", python_count)

average = sum(student["marks"]) / len(student["marks"])
print("Average Marks:", average)

subjects = student["subjects"]
subjects.add("AI")

print("\nSubjects:")

for subject in subjects:
    print(subject)