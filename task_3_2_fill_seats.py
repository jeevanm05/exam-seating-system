# Task 3.2: Fill columns 1, 3, 5 from Group A and columns 2, 4, 6 from Group B
from task_1_4_read_and_search import load_students
from task_2_1_room_list import get_rooms
from task_3_1_make_groups import make_two_groups


def create_seating_plan(students, rooms):
    group_a, group_b = make_two_groups(students)
    idx_a = 0
    idx_b = 0

    seating_plan = []

    for room in rooms:
        room_no = room["room_no"]
        floor = room["floor"]
        rows = room["rows"]
        cols = room["cols"]

        for r in range(rows):
            row_letter = chr(ord("A") + r)
            for c in range(1, cols + 1):
                seat_no = f"{row_letter}{c}"

                if c in (1, 3, 5):  # Odd columns -> Group A
                    if idx_a < len(group_a):
                        student = group_a[idx_a]
                        idx_a += 1
                    else:
                        continue
                else:  # Even columns (2, 4, 6) -> Group B
                    if idx_b < len(group_b):
                        student = group_b[idx_b]
                        idx_b += 1
                    else:
                        continue

                seating_plan.append({
                    "room_no": room_no,
                    "floor": floor,
                    "seat_no": seat_no,
                    "row": r,
                    "col": c,
                    "roll_no": student["roll_no"],
                    "name": student["name"],
                    "course": student["course"],
                })

    return seating_plan


def print_room_summary(seating_plan, rooms):
    for room in rooms:
        r_no = room["room_no"]
        assigned = [s for s in seating_plan if s["room_no"] == r_no]
        print(f"\n=== Room {r_no} ({room['floor']}) — {len(assigned)} students seated ===")
        for r in range(room["rows"]):
            row_letter = chr(ord("A") + r)
            row_items = []
            for c in range(1, room["cols"] + 1):
                seat_no = f"{row_letter}{c}"
                match = next((s for s in assigned if s["seat_no"] == seat_no), None)
                if match:
                    row_items.append(f"{seat_no}:{match['course']:<5}")
                else:
                    row_items.append(f"{seat_no}:EMPTY")
            print("  " + " | ".join(row_items))


if __name__ == "__main__":
    students = load_students("data/students.xlsx")
    rooms = get_rooms()
    plan = create_seating_plan(students, rooms)

    print(f"Total students seated: {len(plan)} / {len(students)}")
    print_room_summary(plan, rooms)