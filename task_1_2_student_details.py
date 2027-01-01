# Task 1.2: Student Details using input() and f-strings

print("=== Enter Student Details ===")
roll_no = input("Enter Roll Number: ").strip()
name = input("Enter Student Name: ").strip()
course = input("Enter Course (e.g., BSc CS, BCom, BA): ").strip()

print("\n--- Student Record ---")
print(f"Roll Number : {roll_no}")
print(f"Name        : {name}")
print(f"Course      : {course}")
print("----------------------")