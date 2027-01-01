# Task 3.3: Verify no two students of the same course sit side by side
# and no seat is used twice
from task_1_4_read_and_search import load_students
from task_2_1_room_list import get_rooms
from task_3_2_fill_seats import create_seating_plan


def check_seating_rules(seating_plan):
    errors = []
    used_seats = set()

    # Map (room_no, row, col) -> student entry for neighbor checks
    seat_map = {}

    for entry in seating_plan:
        seat_key = (entry["room_no"], entry["seat_no"])

        # Rule 1: No seat is used twice
        if seat_key in used_seats:
            errors.append(
                f"Duplicate seat: Room {entry['room_no']} Seat {entry['seat_no']} is assigned more than once."
            )
        else:
            used_seats.add(seat_key)

        seat_map[(entry["room_no"], entry["row"], entry["col"])] = entry

    # Rule 2: No two students of the same course sit side by side in a row
    for (room_no, row, col), student in seat_map.items():
        right_neighbor = seat_map.get((room_no, row, col + 1))
        if right_neighbor and right_neighbor["course"] == student["course"]:
            errors.append(
                f"Rule broken in Room {room_no}: "
                f"{student['seat_no']} ({student['course']}) and "
                f"{right_neighbor['seat_no']} ({right_neighbor['course']}) sit side by side."
            )

    return len(errors) == 0, errors


if __name__ == "__main__":
    students = load_students("data/students.xlsx")
    rooms = get_rooms()
    plan = create_seating_plan(students, rooms)

    is_valid, issues = check_seating_rules(plan)

    if is_valid:
        print(f"PASS: All {len(plan)} seats follow the seating rules! No duplicates and no same-course neighbors.")
    else:
        print(f"FAIL: Found {len(issues)} issue(s):")
        for issue in issues:
            print(f"  - {issue}")