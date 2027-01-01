# Task 2.2: Print a room seat grid (A1, A2, ..., E6) using nested loops


def generate_seat_grid(rows=5, cols=6):
    grid = []
    for r in range(rows):
        row_letter = chr(ord("A") + r)  # 0 -> A, 1 -> B, 2 -> C, ...
        row_seats = []
        for c in range(1, cols + 1):
            row_seats.append(f"{row_letter}{c}")
        grid.append(row_seats)
    return grid


def print_seat_grid(room_no, rows=5, cols=6):
    grid = generate_seat_grid(rows, cols)
    print(f"=== Room {room_no} Seat Grid ({rows}x{cols}) ===")
    for row in grid:
        print("  " + "  ".join(f"{seat:>3}" for seat in row))
    print("=" * 34)


if __name__ == "__main__":
    print_seat_grid("101", rows=5, cols=6)