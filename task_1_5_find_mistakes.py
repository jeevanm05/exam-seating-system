# Task 1.5: Find empty names, empty courses, and repeated roll numbers in students.xlsx
from openpyxl import load_workbook


def find_mistakes(file_path="data/students.xlsx"):
    wb = load_workbook(file_path)
    ws = wb.active

    mistakes = []
    seen_rolls = {}  # roll_no -> first row number where it appeared

    # start=2 because row 1 is the header row
    for row_num, row in enumerate(ws.iter_rows(min_row=2, values_only=True), start=2):
        roll_no = str(row[0]).strip() if row[0] is not None else ""
        name = str(row[1]).strip() if row[1] is not None else ""
        course = str(row[2]).strip() if row[2] is not None else ""

        if not name:
            mistakes.append((row_num, "Empty name"))

        if not course:
            mistakes.append((row_num, "Empty course"))

        if roll_no:
            key = roll_no.upper()
            if key in seen_rolls:
                mistakes.append((row_num, f"Repeated roll number '{roll_no}' (first seen at row {seen_rolls[key]})"))
            else:
                seen_rolls[key] = row_num
        else:
            mistakes.append((row_num, "Empty roll number"))

    return mistakes


if __name__ == "__main__":
    issues = find_mistakes("data/students.xlsx")

    if not issues:
        print("No mistakes found in data/students.xlsx! All 60 records look clean.")
    else:
        print(f"Found {len(issues)} mistake(s):")
        for row_num, problem in issues:
            print(f"  Row {row_num}: {problem}")