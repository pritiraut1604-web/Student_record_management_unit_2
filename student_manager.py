"""Core functions for managing student records using Python collections."""
import json
import os

DATA_FILE = "students.json"

class StudentManager:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.students = []  # List of dictionaries: all student profiles
        self.load_data()

    def load_data(self):
        """Load records from JSON if it exists; otherwise start empty."""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r", encoding="utf-8") as file:
                    self.students = json.load(file)
            except (json.JSONDecodeError, OSError):
                self.students = []
        else:
            self.students = []

    def save_data(self):
        """Persist records after changes so they remain after program exit."""
        with open(self.data_file, "w", encoding="utf-8") as file:
            json.dump(self.students, file, indent=2, ensure_ascii=False)

    @staticmethod
    def _valid_marks(marks):
        return all(0 <= mark <= 100 for mark in marks)

    def add_student(self, roll_number, name, department, subjects, marks, attendance, email, address, dob, registration_number):
        roll_number = roll_number.strip()
        if not roll_number:
            print("Roll number cannot be blank.")
            return False
        if self.search_by_roll(roll_number, announce=False):
            print("A student with this roll number already exists.")
            return False
        if not marks or not self._valid_marks(marks):
            print("Enter marks from 0 to 100.")
            return False
        if len(subjects) != len(marks):
            print("Subjects and marks must have the same number of items.")
            return False
        profile = {
            "roll_number": roll_number,
            "registration_number": registration_number.strip(),
            "name": name.strip().title(),
            "department": department.strip().title(),
            "subjects": [s.strip().title() for s in subjects],
            "marks": marks,
            "attendance": max(0, min(100, attendance)),
            "email": email.strip(),
            "address": address.strip(),
            "date_of_birth": list(dob),  # tuple input converted for JSON storage
        }
        self.students.append(profile)
        self.save_data()
        print("Student added.")
        return True

    def add_student_from_input(self):
        print("\n-- Add student --")
        roll = input("Roll number: ")
        reg = input("Registration number: ")
        name = input("Full name: ")
        dept = input("Department: ")
        subjects = input("Subjects (comma-separated): ").split(",")
        subjects = [s.strip() for s in subjects if s.strip()]
        marks = []
        for subject in subjects:
            while True:
                try:
                    mark = float(input(f"Marks in {subject} (0-100): "))
                    if 0 <= mark <= 100:
                        marks.append(mark)
                        break
                    print("Marks must be between 0 and 100.")
                except ValueError:
                    print("Please enter a numeric mark.")
        try:
            attendance = float(input("Attendance percentage (0-100): "))
            if not 0 <= attendance <= 100:
                print("Out of range; storing 0.")
                attendance = 0
        except ValueError:
            print("Invalid attendance; storing 0.")
            attendance = 0
        email = input("Email: ")
        address = input("Address: ")
        dob_text = input("Date of birth (YYYY-MM-DD): ").strip()
        dob = tuple(dob_text.split("-")) if len(dob_text.split("-")) == 3 else tuple()
        self.add_student(roll, name, dept, subjects, marks, attendance, email, address, dob, reg)

    def search_by_roll(self, roll_number, announce=True):
        for student in self.students:
            if student["roll_number"].lower() == roll_number.strip().lower():
                if announce:
                    self.print_student(student)
                return student
        if announce:
            print("Student not found.")
        return None

    def search_student(self):
        self.search_by_roll(input("Enter roll number to search: "))

    def update_student(self):
        student = self.search_by_roll(input("Roll number to update: "), announce=False)
        if not student:
            print("Student not found.")
            return
        print("Fields: name, department, email, address, attendance")
        field = input("Field to update: ").strip().lower()
        if field not in {"name", "department", "email", "address", "attendance"}:
            print("Unsupported field.")
            return
        value = input("New value: ").strip()
        if field == "attendance":
            try:
                value = float(value)
                if not 0 <= value <= 100:
                    print("Attendance must be 0-100.")
                    return
            except ValueError:
                print("Enter a number.")
                return
        elif field in {"name", "department"}:
            value = value.title()
        student[field] = value
        self.save_data()
        print("Student record updated.")

    def delete_student(self):
        student = self.search_by_roll(input("Roll number to delete: "), announce=False)
        if not student:
            print("Student not found.")
            return
        confirm = input(f"Delete {student['name']}? (y/n): ").strip().lower()
        if confirm == "y":
            self.students.remove(student)
            self.save_data()
            print("Record deleted.")
        else:
            print("Deletion cancelled.")

    @staticmethod
    def print_student(student):
        print("\n" + "-" * 40)
        for key, value in student.items():
            print(f"{key.replace('_', ' ').title()}: {value}")
        if student.get("marks"):
            print(f"Average Marks: {sum(student['marks']) / len(student['marks']):.2f}")
        print("-" * 40)

    def display_all(self):
        if not self.students:
            print("No student records yet.")
            return
        for student in self.students:
            self.print_student(student)

    def average_marks(self, student):
        marks = student.get("marks", [])
        return sum(marks) / len(marks) if marks else 0

    def show_average(self):
        if not self.students:
            print("No records to calculate.")
            return
        averages = [self.average_marks(s) for s in self.students]
        overall = sum(averages) / len(averages)
        print(f"Average of student averages: {overall:.2f}")

    def highest_scorer(self):
        return max(self.students, key=lambda s: self.average_marks(s), default=None)

    def show_highest_scorer(self):
        student = self.highest_scorer()
        if student:
            print("Highest scorer (based on average marks):")
            self.print_student(student)
        else:
            print("No records to report.")

    def list_by_department(self):
        department = input("Department to list: ").strip().title()
        matches = [s for s in self.students if s["department"] == department]
        if matches:
            for student in matches:
                self.print_student(student)
        else:
            print("No students found in that department.")

    def count_students(self):
        return len(self.students)

    def show_unique_collections(self):
        departments = {s["department"] for s in self.students}
        subjects = {subject for s in self.students for subject in s["subjects"]}
        print("Departments:", sorted(departments) if departments else "None")
        print("Subjects:", sorted(subjects) if subjects else "None")

    def get_student_average(self, roll_number):
        student = self.search_by_roll(roll_number, announce=False)
        return self.average_marks(student) if student else None
