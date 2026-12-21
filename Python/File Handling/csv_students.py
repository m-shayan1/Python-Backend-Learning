# Practicing reading and writing a CSV file
import csv

students = [
    ["Name", "Age", "Course"],
    ["Ali", 20, "Python"],
    ["Sara", 22, "FastAPI"],
    ["Usman", 21, "SQL"]
]

# Write to CSV
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("Saved students.csv!\n")

# Read from CSV
with open("students.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)