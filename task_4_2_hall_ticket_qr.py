# Task 4.2: Add a QR code holding ONLY the roll number to the hall ticket PDF
import os
import qrcode
from task_2_3_exam_timetable import get_exam_timetable
from task_3_5_save_and_load_plan import load_seating_plan
from task_4_1_hall_ticket_pdf import create_hall_ticket


def generate_qr_code(roll_no, qr_folder="output/temp_qr"):
    os.makedirs(qr_folder, exist_ok=True)
    qr_path = os.path.join(qr_folder, f"{roll_no}.png")

    qr_img = qrcode.make(roll_no).convert("RGB")  # Convert to RGB for PDF viewer compatibility
    qr_img.save(qr_path)
    return qr_path


if __name__ == "__main__":
    plan = load_seating_plan("data/seating.xlsx")
    timetable = get_exam_timetable()

    sample_student = plan[0]
    roll_no = sample_student["roll_no"]

    qr_path = generate_qr_code(roll_no)
    out_file = f"output/sample_hall_ticket_qr_{roll_no}.pdf"
    create_hall_ticket(sample_student, timetable, out_file, qr_path=qr_path)

    print(f"Generated QR code: {qr_path}")
    print(f"Created hall ticket with QR code: {out_file}")