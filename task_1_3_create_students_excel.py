# Task 1.3: Create students.xlsx with 60 fictional students (4 courses, 15 each)
from openpyxl import Workbook
import os

# Create a 'data' folder if it doesn't exist
os.makedirs("data", exist_ok=True)

courses = {
    "CSE": "CS",
    "ECE": "EC",
    "MECH": "ME",
    "CIVIL": "CE",
}

first_names = [
    "Aarav", "Vivaan", "Aditya", "Vihaan", "Arjun",
    "Sai", "Reyansh", "Ayaan", "Krishna", "Ishaan",
    "Ananya", "Diya", "Saanvi", "Aadhya", "Kavya",
]

last_names = [
    "Sharma", "Verma", "Nair", "Patel", "Reddy",
    "Iyer", "Rao", "Menon", "Das", "Gupta",
    "Kumar", "Joshi", "Kulkarni", "Bhat", "Mehta",
]

wb = Workbook()
ws = wb.active
ws.title = "Students"

# Header row
ws.append(["Roll Number", "Name", "Course"])

# Generate 15 students per course (60 total)
for course_name, prefix in courses.items():
    for i in range(1, 16):
        roll_no = f"MIT27{prefix}{i:03d}"
        name = f"{first_names[(i - 1) % len(first_names)]} {last_names[(i - 1 + len(course_name)) % len(last_names)]}"
        ws.append([roll_no, name, course_name])

file_path = "data/students.xlsx"
wb.save(file_path)
print(f"Created {file_path} with 60 students across 4 courses.")