# Task 2.1: Store 3 rooms (5 rows x 6 columns) and calculate total seats


def get_rooms():
    return [
        {"room_no": "101", "floor": "Ground Floor", "rows": 5, "cols": 6},
        {"room_no": "102", "floor": "Ground Floor", "rows": 5, "cols": 6},
        {"room_no": "201", "floor": "First Floor", "rows": 5, "cols": 6},
    ]


def calculate_room_seats(room):
    return room["rows"] * room["cols"]


def calculate_total_seats(rooms):
    return sum(calculate_room_seats(room) for room in rooms)


if __name__ == "__main__":
    rooms = get_rooms()

    print("=== Exam Rooms ===")
    for room in rooms:
        seats = calculate_room_seats(room)
        print(
            f"Room {room['room_no']} ({room['floor']}): "
            f"{room['rows']} rows x {room['cols']} cols = {seats} seats"
        )

    total = calculate_total_seats(rooms)
    print(f"\nTotal Rooms : {len(rooms)}")
    print(f"Total Seats : {total}")