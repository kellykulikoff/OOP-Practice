import re

# Part 1: Class Definition
class Student:
    def __init__(self, name, email, grades=None):
        """
        Initialize the Student object with name, email, and optional list of grades.
        If no grades are provided, initialize an empty list.
        """
        self.name = name
        self.email = email
        self.grades = grades if grades is not None else []

    def add_grade(self, grade):
        """
        Add a new grade to the student's grades list.
        """
        self.grades.append(grade)

    def average_grade(self):
        """
        Calculate and return the average of the student's grades.
        Return 0 if there are no grades.
        """
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def display_info(self):
        """
        Print the student's name, email, and grades.
        """
        print(f"Name: {self.name}")
        print(f"Email: {self.email}")
        print(f"Grades: {self.grades}")

    # Part 4: Tuple Practice
    def grades_tuple(self):
        """
        Return the student's grades as an immutable tuple.
        """
        return tuple(self.grades)

# Part 2: Working with Objects
# Create 3 student objects with different names, emails, and initial grades
student1 = Student("Alice", "alice@domain.com", [85, 90, 95])
student2 = Student("Bob", "bob@domain.com", [70, 80, 75])
student3 = Student("Charlie", "charlie@domain.com", [92, 88, 96])

# Add 2 new grades to each student
student1.add_grade(87)
student1.add_grade(93)

student2.add_grade(82)
student2.add_grade(78)

student3.add_grade(93)
student3.add_grade(89)

# Print information and average grade for each student
print("Student 1 Info:")
student1.display_info()
print(f"Average Grade: {student1.average_grade()}\n")

print("Student 2 Info:")
student2.display_info()
print(f"Average Grade: {student2.average_grade()}\n")

print("Student 3 Info:")
student3.display_info()
print(f"Average Grade: {student3.average_grade()}\n")

# Part 3: Dictionary & Set Integration
# Create a dictionary mapping each student’s email to their Student object
student_dict = {
    student1.email: student1,
    student2.email: student2,
    student3.email: student3
}

# Function to retrieve a student object by email safely
def get_student_by_email(email):
    """
    Retrieve a Student object from the dictionary using the provided email.
    Returns None if the email is not found.
    """
    return student_dict.get(email)

# Demonstrate the function
retrieved_student = get_student_by_email("alice@domain.com")
if retrieved_student:
    print("Retrieved Student by Email:")
    retrieved_student.display_info()
    print()

# Create a set of all unique grades across all students
unique_grades = set()
for student in [student1, student2, student3]:
    unique_grades.update(student.grades)
print(f"Unique Grades Across All Students: {unique_grades}\n")

# Part 4: Tuple Practice
# Demonstrate tuple immutability
t = student1.grades_tuple()
try:
    t[0] = 100  # Attempt to modify the tuple
except TypeError:
    print("Tuples are immutable: Cannot modify tuple elements.\n")

# Part 5: List Operations
# Remove the last grade from each student’s grades list
for student in [student1, student2, student3]:
    if student.grades:  # Check if there are grades to pop
        student.grades.pop()

# Access and print the first and last grade for each student, and the number of grades
for i, student in enumerate([student1, student2, student3], 1):
    if student.grades:
        print(f"Student {i} After Pop:")
        print(f"First Grade: {student.grades[0]}")
        print(f"Last Grade: {student.grades[-1]}")
        print(f"Number of Grades: {len(student.grades)}\n")
    else:
        print(f"Student {i} has no grades left.\n")

# Part 6: Bonus Tasks
# Use regular expressions to validate each student’s email (format: name@domain.com)
email_pattern = r"^\w+@\w+\.\w+$"  # Simple regex for name@domain.com format

for student in [student1, student2, student3]:
    if re.match(email_pattern, student.email):
        print(f"{student.email} is a valid email.")
    else:
        print(f"{student.email} is an invalid email.")

print()

# Count how many grades are above 90 across all students
count_above_90 = 0
for student in [student1, student2, student3]:
    count_above_90 += sum(1 for grade in student.grades if grade > 90)
print(f"Number of Grades Above 90 Across All Students: {count_above_90}")