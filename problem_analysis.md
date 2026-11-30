# Problem Analysis

## Objective
Build a Student Record and Academic Management System that stores, organizes, updates, and retrieves student academic information using Python's built-in data structures.

## Inputs
- Roll number and registration number
- Name and department
- Subjects and marks
- Attendance percentage
- Email, address, date of birth

## Outputs
- Student profile
- Confirmation/error messages
- Student count
- Average marks
- Highest scorer by average
- Students grouped/filtered by department
- Unique department and subject collections

## Data structure selection
| Data | Structure | Reason |
|---|---|---|
| Name, department, email, address | String | Text values |
| Catalogue of profiles, subjects, marks | List | Ordered, changeable collection |
| Date-of-birth components | Tuple | Fixed grouped values while entered |
| Unique departments and subjects | Set | Automatically removes duplicates |
| One profile | Dictionary | Named key-value fields |

## Core operations
1. Add record: reject duplicate roll number; validate marks; save.
2. Search: match roll number case-insensitively.
3. Update: modify supported fields after finding a record.
4. Delete: request confirmation and remove.
5. Average: calculate each student's mark average, then average those student averages.
6. Highest scorer: student with the highest average marks.
7. Department filter: display matching records.
8. Count: report number of records.

## Assumptions
- Each student has one mark per listed subject.
- Marks and attendance are percentages from 0 to 100.
- Highest scorer is determined by average marks.
- The app is a local CLI demo; JSON is used for persistence.
