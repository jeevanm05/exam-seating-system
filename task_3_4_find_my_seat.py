# Task 3.4: Type a roll number and show the student's room, floor, and seat number
from task_1_4_read_and_search import load_students
from task_2_1_room_list import get_rooms
from task_3_2_fill_seats import create_seating_plan


def find_seat(seating_plan, roll_no):
    target = roll_no.strip().upper()
    for entry in seating_plan:
        if entry["roll_no"].upper() == target:
            return entry
    return None


if __name__ == "__main__":
    students = load_students("data/students.xlsx")
    rooms = get_rooms()
    plan = create_seating_plan(students, rooms)

    roll_no = input("Enter Roll Number to find seat (e.g., MIT27CS001): ")
    result = find_seat(plan, roll_no)

    if result:
        print("\n--- Seat Found ---")
        print(f"Roll Number : {result['roll_no']}")
        print(f"Name        : {result['name']}")
        print(f"Course      : {result['course']}")
        print(f"Room        : {result['room_no']}")
        print(f"Floor       : {result['floor']}")
        print(f"Seat Number : {result['seat_no']}")
        print("------------------")
    else:
        print(f"\nNo seat found for roll number: {roll_no}")