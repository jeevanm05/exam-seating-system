# Task 4.5: Generate a one-page PDF attendance sheet per room with signature boxes
import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from task_2_1_room_list import get_rooms
from task_3_5_save_and_load_plan import load_seating_plan

COLLEGE_NAME = "Meridian Institute of Technology"
EXAM_TITLE = "End Semester Examinations - May 2027"

def create_attendance_sheet(room, room_students, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # Sort students by seat number for easy checking in the room
    sorted_students = sorted(room_students, key=lambda s: s["seat_no"])

    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.set_auto_page_break(auto=False)
    pdf.add_page()

    # Header
    pdf.set_font("Helvetica", "B", 15)
    pdf.set_text_color(20, 50, 100)
    pdf.cell(0, 8, COLLEGE_NAME, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 6, EXAM_TITLE, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(
        0, 6,
        f"ATTENDANCE SHEET - Room {room['room_no']} ({room['floor']})",
        new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C"
    )
    pdf.ln(3)

    # Exam Day / Date / Invigilator Info line
    pdf.set_font("Helvetica", "", 9.5)
    pdf.cell(65, 6, "Date: _____________________", align="L")
    pdf.cell(65, 6, "Time: _____________________", align="C")
    pdf.cell(60, 6, f"Total Seated: {len(sorted_students)}", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="R")
    pdf.ln(2)

    # Table Header (Total width = 190mm)
    col_widths = [18, 34, 60, 23, 55]
    headers = ["Seat", "Roll Number", "Student Name", "Course", "Signature"]

    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_fill_color(230, 238, 250)
    for w, h in zip(col_widths, headers):
        pdf.cell(w, 7, h, border=1, align="C", fill=True)
    pdf.ln()

    # Table Rows (compact height so up to 30 students fit comfortably on 1 page)
    row_h = 6.8
    pdf.set_font("Helvetica", "", 9)
    if sorted_students:
        for s in sorted_students:
            pdf.cell(col_widths[0], row_h, s["seat_no"], border=1, align="C")
            pdf.cell(col_widths[1], row_h, s["roll_no"], border=1, align="C")
            pdf.cell(col_widths[2], row_h, s["name"], border=1, align="L")
            pdf.cell(col_widths[3], row_h, s["course"], border=1, align="C")
            pdf.cell(col_widths[4], row_h, "", border=1, align="C")  # Blank signature box
            pdf.ln()
    else:
        pdf.cell(sum(col_widths), 10, "No students assigned to this room.", border=1, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Invigilator Summary Footer
    pdf.set_xy(10, 268)
    pdf.set_font("Helvetica", "", 9.5)
    pdf.cell(60, 7, "Present: _________", align="L")
    pdf.cell(60, 7, "Absent: _________", align="L")
    pdf.cell(70, 7, "Invigilator Sign: ___________________", align="R")

    pdf.output(output_path)
    return output_path


def generate_all_attendance_sheets(seating_plan, rooms, output_folder="output/attendance_sheets"):
    generated = []
    for room in rooms:
        room_no = room["room_no"]
        room_students = [s for s in seating_plan if s["room_no"] == room_no]
        out_path = os.path.join(output_folder, f"Room_{room_no}_Attendance_Sheet.pdf")
        create_attendance_sheet(room, room_students, out_path)
        generated.append(out_path)
    return generated


if __name__ == "__main__":
    plan = load_seating_plan("data/seating.xlsx")
    rooms = get_rooms()
    files = generate_all_attendance_sheets(plan, rooms)
    print(f"Generated {len(files)} attendance sheets in 'output/attendance_sheets/':")
    for f in files:
        print(f"  - {f}")
