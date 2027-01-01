# Task 4.1: Generate a sample Hall Ticket PDF using fpdf2
import os
from fpdf import FPDF
from fpdf.enums import XPos, YPos
from task_2_3_exam_timetable import get_exam_timetable
from task_3_5_save_and_load_plan import load_seating_plan

COLLEGE_NAME = "Meridian Institute of Technology"
EXAM_TITLE = "End Semester Examinations - May 2027"


def create_hall_ticket(student_seat, timetable, output_path, qr_path=None):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Outer border
    pdf.rect(10, 10, 190, 277)

    # Header
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(20, 50, 100)
    pdf.cell(0, 12, COLLEGE_NAME, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(0, 0, 0)
    pdf.cell(0, 8, EXAM_TITLE, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "HALL TICKET", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
    pdf.ln(5)

    # Horizontal line
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(6)

    # Student & Seat Details
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(45, 8, "Roll Number:", border=0)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(75, 8, student_seat["roll_no"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(45, 8, "Student Name:", border=0)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(75, 8, student_seat["name"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(45, 8, "Course:", border=0)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(75, 8, student_seat["course"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(45, 8, "Room & Floor:", border=0)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(75, 8, f"Room {student_seat['room_no']} ({student_seat['floor']})", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(45, 8, "Seat Number:", border=0)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(180, 30, 30)
    pdf.cell(75, 8, student_seat["seat_no"], new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_text_color(0, 0, 0)

    # Optional QR code (used in Task 4.2)
    if qr_path and os.path.exists(qr_path):
        pdf.image(qr_path, x=155, y=46, w=32)

    pdf.ln(8)

    # Exam Timetable Table
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_fill_color(230, 238, 250)
    pdf.cell(20, 9, "Day", border=1, align="C", fill=True)
    pdf.cell(40, 9, "Date", border=1, align="C", fill=True)
    pdf.cell(35, 9, "Time", border=1, align="C", fill=True)
    pdf.cell(85, 9, "Subject", border=1, align="C", fill=True, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.set_font("Helvetica", "", 10)
    course = student_seat["course"]
    for exam in timetable:
        subject = exam["subjects"].get(course, "N/A")
        pdf.cell(20, 9, f"Day {exam['day']}", border=1, align="C")
        pdf.cell(40, 9, exam["date"].strftime("%d-%b-%Y"), border=1, align="C")
        pdf.cell(35, 9, exam["start_time"].strftime("%I:%M %p"), border=1, align="C")
        pdf.cell(85, 9, subject, border=1, align="L", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.ln(20)

    # Signatures
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(90, 8, "Student Signature: ___________________", align="L")
    pdf.cell(90, 8, "Controller of Examinations: ___________________", align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    # Required Disclaimer
    pdf.set_y(-30)
    pdf.set_font("Helvetica", "I", 10)
    pdf.set_text_color(120, 120, 120)
    pdf.cell(0, 8, "Sample - not valid for any real exam", align="C")

    pdf.output(output_path)
    return output_path


if __name__ == "__main__":
    plan = load_seating_plan("data/seating.xlsx")
    timetable = get_exam_timetable()

    sample_student = plan[0]
    out_file = f"output/sample_hall_ticket_{sample_student['roll_no']}.pdf"
    create_hall_ticket(sample_student, timetable, out_file)
    print(f"Created sample hall ticket: {out_file}")