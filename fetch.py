import numpy as np
try:
    # Load the CSV file
    data = np.genfromtxt('students_enrollment.csv', delimiter=',', dtype=str, skip_header=1)
    # Check if data is empty
    if data.size == 0:
        print("No enrollment data found. Please run the Student Enrollment System and add students first.")
    else:
        # Perform aggregate operations
        unique_courses, enrollments_count = np.unique(data[:, 1], return_counts=True)
        print("Enrollment Summary by Course:")
        for course, count in zip(unique_courses, enrollments_count):
            print(f"{course}: {count} student(s) enrolled")
        print(f"\nTotal Unique Courses: {len(unique_courses)}")
        print(f"Total Enrollment Events: {np.sum(enrollments_count)}")
except FileNotFoundError:
    print("The file 'students_enrollment.csv' was not found. Please run the Student Enrollment System and add students first.")
