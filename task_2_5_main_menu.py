# Task 2.5: Main console menu using a while loop with invalid input handling
from task_1_4_read_and_search import load_students, search_by_roll
from task_1_5_find_mistakes import find_mistakes
from task_2_1_room_list import get_rooms, calculate_room_seats, calculate_total_seats
from task_2_2_seat_grid import print_seat_grid
from task_2_3_exam_timetable import get_exam_timetable, print_timetable
from task_2_4_seat_count_check import check_seat_capacity


def show_students_menu():
    students = load_students("data/students.xlsx")
    print(f"\n--- Students ({len(students)} loaded) ---")
    print("1. Search student by Roll Number")
    print("2. Check student list for mistakes")
    choice = input("Choose an option (1-2): ").strip()

    if choice == "1":
        roll = input("Enter Roll Number (e.g., MIT27CS001): ")
        result = search_by_roll(students, roll)
        if result:
            print(f"Found: {result['roll_no']} | {result['name']} | {result['course']}")
        else:
            print(f"No student found with roll number: {roll}")
    elif choice == "2":
        issues = find_mistakes("data/students.xlsx")
        if not issues:
            print("No mistakes found! All student records look clean.")
        else:
            for row_num, problem in issues:
                print(f"  Row {row_num}: {problem}")
    else:
        print("Invalid choice. Returning to main menu.")


def show_rooms_menu():
    rooms = get_rooms()
    print("\n--- Rooms ---")
    for room in rooms:
        seats = calculate_room_seats(room)
        print(f"Room {room['room_no']} ({room['floor']}): {room['rows']}x{room['cols']} = {seats} seats")
    print(f"Total Seats: {calculate_total_seats(rooms)}")

    view = input("Enter a room number to view its seat grid (or press Enter to skip): ").strip()
    if view:
        matching = [r for r in rooms if r["room_no"] == view]
        if matching:
            r = matching[0]
            print_seat_grid(r["room_no"], r["rows"], r["cols"])
        else:
            print(f"Room '{view}' not found.")


def show_exams_menu():
    timetable = get_exam_timetable()
    print_timetable(timetable)


def show_seating_menu():
    students = load_students("data/students.xlsx")
    rooms = get_rooms()
    total_seats = calculate_total_seats(rooms)
    _, message = check_seat_capacity(len(students), total_seats)
    print("\n--- Seating ---")
    print(message)
    print("(Full seating plan generation is coming in Level 3!)")


def main():
    while True:
        print("\n====================================")
        print("  Exam Seating & Hall Ticket System ")
        print("====================================")
        print("1. Students")
        print("2. Rooms")
        print("3. Exams")
        print("4. Seating")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            show_students_menu()
        elif choice == "2":
            show_rooms_menu()
        elif choice == "3":
            show_exams_menu()
        elif choice == "4":
            show_seating_menu()
        elif choice == "5":
            print("Goodbye! Exiting program.")
            break
        else:
            print("Invalid input! Please enter a number between 1 and 5.")


if __name__ == "__main__":
    main()