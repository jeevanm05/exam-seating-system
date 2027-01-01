# Task 3.5: Save seating plan to data/seating.xlsx and load it back
import os
from openpyxl import Workbook, load_workbook
from task_1_4_read_and_search import load_students
from task_2_1_room_list import get_rooms
from task_3_2_fill_seats import create_seating_plan


def save_seating_plan(seating_plan, file_path="data/seating.xlsx"):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "Seating Plan"

    # Header row
    ws.append(["Roll Number", "Name", "Course", "Room", "Floor", "Seat Number"])

    for entry in seating_plan:
        ws.append([
            entry["roll_no"],
            entry["name"],
            entry["course"],
            entry["room_no"],
            entry["floor"],
            entry["seat_no"],
        ])

    wb.save(file_path)
    return file_path


def load_seating_plan(file_path="data/seating.xlsx"):
    if not os.path.exists(file_path):
        return []

    wb = load_workbook(file_path)
    ws = wb.active

    plan = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        roll_no, name, course, room_no, floor, seat_no = row
        plan.append({
            "roll_no": str(roll_no).strip() if roll_no else "",
            "name": str(name).strip() if name else "",
            "course": str(course).strip() if course else "",
            "room_no": str(room_no).strip() if room_no else "",
            "floor": str(floor).strip() if floor else "",
            "seat_no": str(seat_no).strip() if seat_no else "",
        })
    return plan


if __name__ == "__main__":
    file_path = "data/seating.xlsx"

    # Generate and save the plan
    students = load_students("data/students.xlsx")
    rooms = get_rooms()
    plan = create_seating_plan(students, rooms)
    save_seating_plan(plan, file_path)
    print(f"Saved {len(plan)} seat assignments to {file_path}")

    # Load it back to verify persistence
    loaded_plan = load_seating_plan(file_path)
    print(f"Loaded {len(loaded_plan)} seat assignments back from {file_path}")
    print("\nFirst 3 records:")
    for item in loaded_plan[:3]:
        print(f"  {item['roll_no']} | {item['course']:<5} | Room {item['room_no']} | Seat {item['seat_no']}")