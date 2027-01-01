# Task 2.3: Store 3 exam days with date, start time, and subjects per course using datetime
from datetime import date, time


def get_exam_timetable():
    return [
        {
            "day": 1,
            "date": date(2027, 5, 10),
            "start_time": time(9, 30),
            "subjects": {
                "CSE": "Data Structures",
                "ECE": "Digital Electronics",
                "MECH": "Thermodynamics",
                "CIVIL": "Structural Analysis",
            },
        },
        {
            "day": 2,
            "date": date(2027, 5, 12),
            "start_time": time(9, 30),
            "subjects": {
                "CSE": "Operating Systems",
                "ECE": "Signals and Systems",
                "MECH": "Fluid Mechanics",
                "CIVIL": "Geotechnical Engineering",
            },
        },
        {
            "day": 3,
            "date": date(2027, 5, 14),
            "start_time": time(9, 30),
            "subjects": {
                "CSE": "Database Management Systems",
                "ECE": "Microprocessors",
                "MECH": "Strength of Materials",
                "CIVIL": "Surveying",
            },
        },
    ]


def print_timetable(timetable):
    print("=== Exam Timetable ===")
    for exam in timetable:
        formatted_date = exam["date"].strftime("%d-%b-%Y (%A)")
        formatted_time = exam["start_time"].strftime("%I:%M %p")
        print(f"\nDay {exam['day']}: {formatted_date} at {formatted_time}")
        for course, subject in exam["subjects"].items():
            print(f"  {course:<6} : {subject}")
    print("\n======================")


if __name__ == "__main__":
    timetable = get_exam_timetable()
    print_timetable(timetable)