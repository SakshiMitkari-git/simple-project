# Student Marks Analyzer - My First Project

students = [
    {"name": "Sakshi", "marks": 85},
    {"name": "Priya", "marks": 42},
    {"name": "Amit", "marks": 78},
    {"name": "Rahul", "marks": 35},
    {"name": "Neha", "marks": 92},
]

print("--- Student Result ---")

total = 0
topper_name = ""
topper_marks = 0

for student in students:
    name = student["name"]
    marks = student["marks"]
    total = total + marks

    if marks >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print(f"{name} - {marks} Marks - {result}")

    if marks > topper_marks:
        topper_marks = marks
        topper_name = name

average = total / len(students)

print("----------------------")
print(f"Average Marks: {average}")
print(f"Topper: {topper_name} with {topper_marks} marks")