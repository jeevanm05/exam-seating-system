# Task 1.4: Read students.xlsx with openpyxl, store in a list of dicts, and search by roll number
from openpyxl import load_workbook


def load_students(file_path="data/students.xlsx"):
    wb = load_workbook(file_path)
    ws = wb.active

    students = []
    # Skip the header row (row 1) using min_row=2
    for row in ws.iter_rows(min_row=2, values_only=True):
        roll_no, name, course = row[0], row[1], row[2]
        students.append({
            "roll_no": str(roll_no).strip() if roll_no else "",
            "name": str(name).strip() if name else "",
            "course": str(course).strip() if course else "",
        })
    return students


def search_by_roll(students, target_roll):
    target_roll = target_roll.strip().upper()
    for student in students:
        if student["roll_no"].upper() == target_roll:
            return student
    return None


if __name__ == "__main__":
    student_list = load_students()
    print(f"Loaded {len(student_list)} students from data/students.xlsx\n")

    query = input("Enter Roll Number to search (e.g., MIT27CS001): ")
    result = search_by_roll(student_list, query)

    if result:
        print("\n--- Student Found ---")
        print(f"Roll Number : {result['roll_no']}")
        print(f"Name        : {result['name']}")
        print(f"Course      : {result['course']}")
        print("---------------------")
    else:
        print(f"\nNo student found with roll number: {query}")