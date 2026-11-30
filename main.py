"""
Student Record and Academic Management System
Beginner-friendly CLI project demonstrating Python data structures.
"""
from student_manager import StudentManager

def menu():
    print("\n=== Student Record Management System ===")
    print("1. Add student")
    print("2. Search by roll number")
    print("3. Update student")
    print("4. Delete student")
    print("5. Display all students")
    print("6. Calculate average marks")
    print("7. Find highest scorer")
    print("8. List students by department")
    print("9. Count students")
    print("10. Show unique departments and subjects")
    print("0. Exit")

def main():
    manager = StudentManager()
    while True:
        menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            manager.add_student_from_input()
        elif choice == "2":
            manager.search_student()
        elif choice == "3":
            manager.update_student()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            manager.display_all()
        elif choice == "6":
            manager.show_average()
        elif choice == "7":
            manager.show_highest_scorer()
        elif choice == "8":
            manager.list_by_department()
        elif choice == "9":
            print(f"Total students: {manager.count_students()}")
        elif choice == "10":
            manager.show_unique_collections()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()
