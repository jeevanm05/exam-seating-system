# Task 4.4: Generate a one-page PDF seating chart per room with color-coded courses
import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from task_2_1_room_list import get_rooms
from task_3_5_save_and_load_plan import load_seating_plan

COLLEGE_NAME = "Meridian Institute of Technology"

# Light pastel RGB colors for each course
COURSE_COLORS = {
    "CSE": (219, 234, 254),    # Light Blue
    "ECE": (220, 252, 231),    # Light Green
    "MECH": (254, 243, 199),   # Light Amber
    "CIVIL": (243, 232, 255),  # Light Purple
}
EMPTY_COLOR = (245, 245, 245)  # Light Gray


def create_room_seating_chart(room, room_students, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Landscape A4 (297mm x 210mm) with auto page break disabled
    pdf = FPDF(orientation="L", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    # Header
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(20, 50, 100)
    pdf.cell(0, 10, COLLEGE_NAME, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(
        0, 8,
        f"Room Seating Chart - Room {room['room_no']} ({room['floor']})",
        new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C"
    )
    pdf.ln(3)

    # Color Legend
    legend_x = 68
    pdf.set_font("Helvetica", "B", 9)
    for course, (r, g, b) in COURSE_COLORS.items():
        pdf.set_fill_color(r, g, b)
        pdf.set_xy(legend_x, pdf.get_y())
        pdf.cell(35, 7, course, border=1, align="C", fill=True)
        legend_x += 40
    pdf.ln(14)

    # Map seat_no -> student dict
    seat_map = {s["seat_no"]: s for s in room_students}

    # Draw Seat Grid
    rows = room["rows"]
    cols = room["cols"]
    cell_w = 42
    cell_h = 22
    start_x = (297 - (cols * cell_w)) / 2  # Center horizontally
    start_y = pdf.get_y() + 4

    # Board / Front of Room indicator
    pdf.set_fill_color(50, 50, 50)
    pdf.set_text_color(255, 255, 255)
    pdf.set_xy(start_x + 40, start_y - 8)
    pdf.cell((cols * cell_w) - 80, 6, "FRONT OF ROOM / BLACKBOARD", align="C", fill=True)
    pdf.set_text_color(0, 0, 0)

    for r in range(rows):
        row_letter = chr(ord("A") + r)
        for c in range(1, cols + 1):
            seat_no = f"{row_letter}{c}"
            student = seat_map.get(seat_no)

            x = start_x + (c - 1) * cell_w
            y = start_y + r * (cell_h + 3)

            if student:
                bg = COURSE_COLORS.get(student["course"], EMPTY_COLOR)
                pdf.set_fill_color(*bg)
                pdf.rect(x, y, cell_w - 2, cell_h, style="DF")

                pdf.set_xy(x, y + 2.5)
                pdf.set_font("Helvetica", "B", 10)
                pdf.cell(cell_w - 2, 5, seat_no, align="C")

                pdf.set_xy(x, y + 8)
                pdf.set_font("Helvetica", "", 8.5)
                pdf.cell(cell_w - 2, 5, student["roll_no"], align="C")

                pdf.set_xy(x, y + 13.5)
                pdf.set_font("Helvetica", "B", 8.5)
                pdf.cell(cell_w - 2, 5, student["course"], align="C")
            else:
                pdf.set_fill_color(*EMPTY_COLOR)
                pdf.rect(x, y, cell_w - 2, cell_h, style="DF")

                pdf.set_xy(x, y + 8.5)
                pdf.set_font("Helvetica", "I", 9)
                pdf.set_text_color(130, 130, 130)
                pdf.cell(cell_w - 2, 5, f"{seat_no} - EMPTY", align="C")
                pdf.set_text_color(0, 0, 0)

    # Single-page Footer
    pdf.set_xy(0, 195)
    pdf.set_font("Helvetica", "I", 9)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, f"Total Seated: {len(room_students)} / {rows * cols}", align="C")

    pdf.output(output_path)
    return output_path


def generate_all_seating_charts(seating_plan, rooms, output_folder="output/seating_charts"):
    generated = []
    for room in rooms:
        room_no = room["room_no"]
        room_students = [s for s in seating_plan if s["room_no"] == room_no]
        out_path = os.path.join(output_folder, f"Room_{room_no}_Seating_Chart.pdf")
        create_room_seating_chart(room, room_students, out_path)
        generated.append(out_path)
    return generated


if __name__ == "__main__":
    plan = load_seating_plan("data/seating.xlsx")
    rooms = get_rooms()
    files = generate_all_seating_charts(plan, rooms)
    print(f"Generated {len(files)} room seating charts in 'output/seating_charts/':")
    for f in files:
        print(f"  - {f}")
