# Student Enrollment System

A simple Python console application for managing student course enrollments. It saves the data to a CSV file, and a second script reads that file and prints an enrollment summary.

## Features
- Add a student and the course they are enrolling in.
- Remove a student by name (not case-sensitive).
- Display all enrolled students.
- Show the number of students enrolled in each course.
- Save the data to `students_enrollment.csv` and exit.
- Summarize the saved data with NumPy (`fetch.py`).

## Project Structure

```
.
├── Student.py                # Main enrollment program (menu-driven)
├── fetch.py                  # Reads the CSV and prints an enrollment summary
├── students_enrollment.csv   # Saved enrollment data (created by Student.py)
└── README.md
```

## Requirements
- Python 3.7 or newer
- NumPy

```bash
pip install numpy
```

## How to Run

### 1. Manage enrollments
```bash
python Student.py
```

Menu:

```
Student Enrollment System
1. Add Student
2. Remove Student
3. Display Students
4. Display Enrollment Count per Course
5. Save Data to CSV and Exit
```

Choose option **5** to write `students_enrollment.csv`. Data is kept only in memory until you save.

### 2. View the summary
```bash
python fetch.py
```

Example output:

```
Enrollment Summary by Course:
Ai: 1 student(s) enrolled
cs: 1 student(s) enrolled

Total Unique Courses: 2
Total Enrollment Events: 2
```

## CSV Format

```
Student Name,Course
hamza,Ai
ali,cs
```

## How It Works
- `StudentEnrollmentSystem` stores students as `(name, course)` tuples in a list.
- A dictionary keeps the number of enrollments per course.
- Removing the last student of a course deletes that course from the dictionary.
- `fetch.py` loads the CSV with `np.genfromtxt` and counts courses with `np.unique(..., return_counts=True)`.
- If the CSV is missing or empty, `fetch.py` prints a helpful message instead of crashing.

## Known Limitations
- `Student.py` starts empty each run and overwrites the CSV when you save, so earlier data is lost.
- Course names are case-sensitive, so "Ai" and "ai" count as different courses.
- If the CSV has only one student, `fetch.py` can fail because NumPy returns a 1-D array.
- Names containing commas are not handled.
- If two students share a name, only the first match is removed.

## Future Improvements
- Load existing data from the CSV when the program starts.
- Normalize course names and validate input.
- Prevent duplicate enrollments.
- Add a GUI or a database such as SQLite.
