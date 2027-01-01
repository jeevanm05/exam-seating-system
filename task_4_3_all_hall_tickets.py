# Task 4.3: Generate hall tickets with QR codes for all 60 students in course folders
import os
import shutil
from task_2_3_exam_timetable import get_exam_timetable
from task_3_5_save_and_load_plan import load_seating_plan
from task_4_1_hall_ticket_pdf import create_hall_ticket
from task_4_2_hall_ticket_qr import generate_qr_code


def generate_all_hall_tickets(seating_plan, timetable, base_folder="output/hall_tickets"):
    temp_qr_folder = "output/temp_qr"
    count = 0

    for student_seat in seating_plan:
        roll_no = student_seat["roll_no"]
        course = student_seat["course"]

        # Create one subfolder per course
        course_folder = os.path.join(base_folder, course)
        os.makedirs(course_folder, exist_ok=True)

        # Generate QR code (RGB for GitHub PDF compatibility)
        qr_path = generate_qr_code(roll_no, qr_folder=temp_qr_folder)

        # Save hall ticket PDF inside the course folder
        pdf_path = os.path.join(course_folder, f"{roll_no}.pdf")
        create_hall_ticket(student_seat, timetable, pdf_path, qr_path=qr_path)
        count += 1

    # Clean up temporary QR code images after all PDFs are generated
    if os.path.exists(temp_qr_folder):
        shutil.rmtree(temp_qr_folder)

    return count


if __name__ == "__main__":
    plan = load_seating_plan("data/seating.xlsx")
    timetable = get_exam_timetable()

    total = generate_all_hall_tickets(plan, timetable)
    print(f"Generated {total} hall tickets organized by course inside 'output/hall_tickets/'.")