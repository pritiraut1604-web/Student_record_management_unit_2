# Student Record and Academic Management System

A command-line Python project demonstrating **Strings, Lists, Tuples, Sets, and Dictionaries** for student data management.

## Features
- Add student records with duplicate roll-number validation
- Search, update, and delete students
- Display all records
- Calculate average marks and identify the highest scorer (by average)
- Filter students by department
- Count records and show unique departments/subjects
- Automatically save records in `students.json`

## Data structures used
- **Strings:** names, departments, email, address
- **Lists:** student records, subjects, marks
- **Tuples:** date-of-birth components passed as fixed grouped data
- **Sets:** unique departments and subjects
- **Dictionaries:** complete student profile

## Requirements
Python 3.8+ (no third-party packages required).

## Run
```bash
python main.py
```

Records are saved in `students.json` in the project directory.

## Example record
The program asks for the student details in the terminal. Enter subjects separated by commas and marks for each subject. Marks and attendance are validated from 0 to 100.

## Project files
- `main.py`: menu and user interaction
- `student_manager.py`: record management logic
- `students.json`: local data store (starts empty)
- `docs/`: analysis, algorithms, pseudocode, test plan, and flowcharts

## GitHub upload
1. Create a new repository on GitHub.
2. Extract this project ZIP.
3. Open a terminal in the extracted folder:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Student Record Management System"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```
   Replace the remote URL with your repository URL.

## Notes
This is an educational demo. Use fictional data while testing; do not put real sensitive student details in a public repository.
