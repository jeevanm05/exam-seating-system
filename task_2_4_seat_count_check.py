# Task 2.4: Compare number of students with total available seats
from task_1_4_read_and_search import load_students
from task_2_1_room_list import get_rooms, calculate_total_seats


def check_seat_capacity(num_students, total_seats):
    if total_seats >= num_students:
        extra = total_seats - num_students
        return True, f"Enough Seats! ({total_seats} seats available for {num_students} students; {extra} extra seat(s).)"
    else:
        shortage = num_students - total_seats
        return False, f"Not Enough Seats! Short by {shortage} seat(s) ({total_seats} seats for {num_students} students)."


if __name__ == "__main__":
    students = load_students("data/students.xlsx")
    rooms = get_rooms()
    total_seats = calculate_total_seats(rooms)

    print("=== Seat Count Check ===")
    print(f"Total Students : {len(students)}")
    print(f"Total Seats    : {total_seats}")

    is_enough, message = check_seat_capacity(len(students), total_seats)
    print(f"Status         : {message}")