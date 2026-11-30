# Test Plan

Use fictional data for all tests.

| ID | Test | Expected |
|---|---|---|
| T01 | Add valid student | Record added and saved |
| T02 | Add same roll number again | Duplicate rejected |
| T03 | Add marks below 0 or above 100 | Invalid marks rejected |
| T04 | Subjects count differs from marks count | Rejected |
| T05 | Search existing roll | Matching profile displayed |
| T06 | Search unknown roll | Student not found |
| T07 | Update existing student's name | Name updated and persisted |
| T08 | Update attendance to 120 | Rejected |
| T09 | Delete and confirm | Record removed |
| T10 | Delete and cancel | Record remains |
| T11 | Display with empty list | Empty-list message |
| T12 | Count empty list | 0 |
| T13 | Calculate average with sample marks 70, 80 | Average 75 |
| T14 | Highest scorer among two students | Student with larger average shown |
| T15 | Department filter with match | Matching records displayed |
| T16 | Unique departments with repeats | Duplicate departments appear once |
| T17 | Restart program after adding | Record is loaded from JSON |

## Dry-run example
Student A: marks [70, 80] → average 75.  
Student B: marks [90, 95] → average 92.5.  
Highest scorer: Student B. Overall average of student averages: (75 + 92.5) / 2 = 83.75.
