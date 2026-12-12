# Practicing dictionaries in Python

student = {
    "name": "Ahmed",
    "age": 20,
    "course": "Python Backend",
    "marks": 85
}

print("Student name:", student["name"])
print("Course:", student.get("course"))

# Updating and adding a new key
student["marks"] = 90
student["city"] = "Lahore"

print("\nFull Student Info:")
for key, value in student.items():
    print(f"{key}: {value}")
