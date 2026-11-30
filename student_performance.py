"""Student Performance Analysis System
Course: 2026CSAE100 - Computational Thinking and Programming

Run: python student_performance.py
The program creates data/students.csv automatically if it does not exist.
The included records are DEMONSTRATION DATA, not actual university marks.
"""

import csv
import os
from statistics import mean

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
CSV_FILE = os.path.join(DATA_DIR, "students.csv")
SUBJECTS = ("Maths", "Python", "English")
FIELDS = ["name", "enrollment", "Maths", "Python", "English"]

DEMO_RECORDS = [
    {"name": "Demo Student 1", "enrollment": "DEMO001", "Maths": "88", "Python": "92", "English": "84"},
    {"name": "Demo Student 2", "enrollment": "DEMO002", "Maths": "72", "Python": "78", "English": "80"},
    {"name": "Demo Student 3", "enrollment": "DEMO003", "Maths": "95", "Python": "90", "English": "90"},
    {"name": "Demo Student 4", "enrollment": "DEMO004", "Maths": "65", "Python": "74", "English": "70"},
    {"name": "Demo Student 5", "enrollment": "DEMO005", "Maths": "82", "Python": "85", "English": "81"},
]


class Student:
    """Stores a student's identity and marks (encapsulation through _marks)."""
    def __init__(self, name, enrollment, marks):
        self.name = name.strip().title()
        self.enrollment = enrollment.strip()
        self._marks = {}
        for subject, mark in zip(SUBJECTS, marks):
            self._marks[subject] = int(mark)

    @property
    def marks(self):
        return self._marks.copy()

    def total(self):
        return sum(self._marks.values())


class PerformanceStudent(Student):
    """Extends Student with performance calculations (inheritance)."""
    def average(self):
        return mean(self._marks.values())

    def grade(self):
        avg = self.average()
        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        elif avg >= 40:
            return "E"
        else:
            return "F"

    def to_row(self):
        row = {"name": self.name, "enrollment": self.enrollment}
        for subject in SUBJECTS:
            row[subject] = self._marks[subject]
        return row


def ensure_data_file():
    """Create a sample CSV on first run; never overwrite an existing file."""
    os.makedirs(DATA_DIR, exist_ok=True)
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(DEMO_RECORDS)


def load_students():
    ensure_data_file()
    students = []
    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                try:
                    marks = [int(row[subject]) for subject in SUBJECTS]
                    if all(0 <= mark <= 100 for mark in marks):
                        students.append(PerformanceStudent(row["name"], row["enrollment"], marks))
                except (ValueError, KeyError, TypeError):
                    continue
    except FileNotFoundError:
        print("Data file is missing. It will be created again.")
        ensure_data_file()
    except OSError as error:
        print("Could not read the data file:", error)
    return students


def save_students(students):
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        for student in students:
            writer.writerow(student.to_row())


def get_valid_mark(subject):
    while True:
        raw = input(f"Enter {subject} marks (0-100): ").strip()
        if not raw.isdigit():
            print("Invalid input. Enter a whole number from 0 to 100.")
            continue
        mark = int(raw)
        if 0 <= mark <= 100:
            return mark
        print("Marks must be between 0 and 100.")


def add_student(students):
    print("\n--- Add Student ---")
    name = input("Student name: ").strip()
    enrollment = input("Enrollment number: ").strip().upper()
    if not name or not enrollment:
        print("Name and enrollment number cannot be empty.")
        return
    if any(s.enrollment.lower() == enrollment.lower() for s in students):
        print("A student with this enrollment number already exists.")
        return
    marks = [get_valid_mark(subject) for subject in SUBJECTS]
    student = PerformanceStudent(name, enrollment, marks)
    students.append(student)
    save_students(students)
    print(f"Student added. Average = {student.average():.2f}, Grade = {student.grade()}")


def display_students(students):
    print("\n--- Student Records ---")
    if not students:
        print("No student records are available.")
        return
    print(f"{'No.':<5}{'Name':<22}{'Enrollment':<15}{'Maths':>8}{'Python':>9}{'English':>10}{'Average':>10}{'Grade':>8}")
    print("-" * 87)
    for number, student in enumerate(students, start=1):
        marks = student.marks
        values = [marks[subject] for subject in SUBJECTS]
        # zip pairs each subject label with its corresponding mark.
        subject_summary = list(zip(SUBJECTS, values))
        print(f"{number:<5}{student.name:<22}{student.enrollment:<15}{values[0]:>8}{values[1]:>9}{values[2]:>10}{student.average():>10.2f}{student.grade():>8}")


def search_student(students):
    print("\n--- Search Student ---")
    key = input("Enter name or enrollment number: ").strip().lower()
    if not key:
        print("Search value cannot be empty.")
        return
    # Membership operator is used for a simple substring/name lookup.
    matches = [s for s in students if key in s.name.lower() or key == s.enrollment.lower()]
    if not matches:
        print("Student not found.")
        return
    for student in matches:
        print(f"{student.name} | {student.enrollment} | Marks: {student.marks} | Average: {student.average():.2f} | Grade: {student.grade()}")


def analyze_performance(students):
    print("\n--- Class Performance Analysis ---")
    if not students:
        print("No records available for analysis.")
        return
    averages = [student.average() for student in students]
    class_average = mean(averages)
    subject_averages = {}
    for subject in SUBJECTS:
        subject_averages[subject] = mean([student.marks[subject] for student in students])
    highest = max(students, key=lambda student: student.average())
    lowest = min(students, key=lambda student: student.average())
    weakest_subject = min(subject_averages, key=subject_averages.get)
    ranked = sorted(students, key=lambda student: student.average(), reverse=True)

    print(f"Number of students: {len(students)}")
    print(f"Class average: {class_average:.2f}")
    print(f"Highest performer: {highest.name} ({highest.average():.2f})")
    print(f"Lowest performer: {lowest.name} ({lowest.average():.2f})")
    print("Subject-wise averages:")
    for subject, average in subject_averages.items():
        print(f"  {subject}: {average:.2f}")
    print(f"Subject needing most attention (lowest average): {weakest_subject}")

    print("\nPerformance ranking:")
    for position, student in enumerate(ranked, start=1):
        print(f"  {position}. {student.name} - {student.average():.2f} ({student.grade()})")

    print("\nSubject average chart (each # represents about 2 marks):")
    for subject, average in subject_averages.items():
        print(f"{subject:<8} {'#' * round(average / 2)} {average:.2f}")

    print("\nGrade distribution:")
    for grade in ("A+", "A", "B", "C", "D", "E", "F"):
        count = sum(1 for student in students if student.grade() == grade)
        print(f"{grade:<3} {'#' * count} ({count})")


def show_menu():
    print("\n========== STUDENT PERFORMANCE ANALYSIS SYSTEM ==========")
    print("1. Add student")
    print("2. Display all student records")
    print("3. Search for a student")
    print("4. Analyze class performance")
    print("5. Exit")


def main():
    students = load_students()
    print("Loaded", len(students), "student record(s).")
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            analyze_performance(students)
        elif choice == "5":
            print("Thank you for using the system. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
