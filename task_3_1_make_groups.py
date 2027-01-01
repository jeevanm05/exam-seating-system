# Task 3.1: Put 2 courses in Group A and 2 courses in Group B, sorted by roll number
from task_1_4_read_and_search import load_students

GROUP_A_COURSES = {"CSE", "ECE"}
GROUP_B_COURSES = {"MECH", "CIVIL"}


def make_two_groups(students):
    group_a = [s for s in students if s["course"] in GROUP_A_COURSES]
    group_b = [s for s in students if s["course"] in GROUP_B_COURSES]

    # Sort each group by roll number
    group_a.sort(key=lambda s: s["roll_no"])
    group_b.sort(key=lambda s: s["roll_no"])

    return group_a, group_b


if __name__ == "__main__":
    students = load_students("data/students.xlsx")
    group_a, group_b = make_two_groups(students)

    print(f"Group A ({', '.join(sorted(GROUP_A_COURSES))}): {len(group_a)} students")
    print(f"  First: {group_a[0]['roll_no']} ({group_a[0]['course']}) | Last: {group_a[-1]['roll_no']} ({group_a[-1]['course']})")

    print(f"\nGroup B ({', '.join(sorted(GROUP_B_COURSES))}): {len(group_b)} students")
    print(f"  First: {group_b[0]['roll_no']} ({group_b[0]['course']}) | Last: {group_b[-1]['roll_no']} ({group_b[-1]['course']})")