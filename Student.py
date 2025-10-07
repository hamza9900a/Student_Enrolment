import csv
import numpy as np
class StudentEnrollmentSystem:
    def __init__(self):
        # Initialize student database with some predefined data
        self.students = []  # This will store student information as tuples: (name, course)
        self.courses = {}  # To count enrollments per course
    def add_student(self):
        # Add a new student to the database
        name = input("Enter student's name: ")
        course = input("Enter course the student is enrolling in: ") 
        # Add to student list and course dictionary
        self.students.append((name, course))
        if course in self.courses:
            self.courses[course] += 1
        else:
            self.courses[course] = 1
        print(f"Student '{name}' has been added to the course '{course}'.")
    def remove_student(self):
        # Remove a student from the database
        name = input("Enter student's name to remove: ")
        student_found = False
        
        for student in self.students:
            if student[0].lower() == name.lower():
                self.students.remove(student)
                self.courses[student[1]] -= 1
                if self.courses[student[1]] == 0:
                    del self.courses[student[1]]
                print(f"Student '{name}' has been removed.")
                student_found = True
                break
        if not student_found:
            print(f"Student '{name}' not found in the enrollment system.")
    def display_students(self):
        # Display all students enrolled in courses
        if not self.students:
            print("No students are enrolled.")
        else:
            print("List of Enrolled Students:")
            for student in self.students:
                print(f"Name: {student[0]}, Course: {student[1]}")
    def display_enrollment_count(self):
        # Display the number of students enrolled in each course
        if not self.courses:
            print("No courses have any students enrolled.")
        else:
            print("Enrollment Count per Course:")
            for course, count in self.courses.items():
                print(f"Course: {course}, Number of Enrollments: {count}")
    def save_to_csv(self):
        # Save students to CSV file
        with open('students_enrollment.csv', mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Student Name', 'Course'])
            for student in self.students:
                writer.writerow(student)
        print("Enrollment data has been saved to 'students_enrollment.csv'.")
# Main program execution
def main():
    system = StudentEnrollmentSystem()
    while True:
        print("\nStudent Enrollment System")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. Display Students")
        print("4. Display Enrollment Count per Course")
        print("5. Save Data to CSV and Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            system.add_student()
        elif choice == '2':
            system.remove_student()
        elif choice == '3':
            system.display_students()
        elif choice == '4':
            system.display_enrollment_count()
        elif choice == '5':
            system.save_to_csv()
            break
        else:
            print("Invalid choice, please try again.")
if __name__ == "__main__":
    main()
