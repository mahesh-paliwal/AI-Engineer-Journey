python_students = {"Mahesh", "Rakesh", "Amit", "Pooja"}

java_students = {"Rakesh", "Amit", "Rahul", "Priya"}

print(f"All Students: {python_students | java_students}")
print(f"Common Students: {python_students & java_students}")
print(f"Only Python Students: {python_students - java_students}")