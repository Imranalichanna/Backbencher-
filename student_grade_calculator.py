# Student Grade Calculator
# Concepts: Variables, Input/Output, and Conditions

print("=== Student Grade Calculator ===")

# Input: get student information and marks
student_name = input("Enter student name: ")
marks = float(input("Enter marks (0-100): "))

# Condition: validate marks
if marks < 0 or marks > 100:
    print("Invalid marks! Please enter a value between 0 and 100.")
else:
    # Condition: determine grade
    if marks >= 90:
        grade = "A"
    elif marks >= 80:
        grade = "B"
    elif marks >= 70:
        grade = "C"
    elif marks >= 60:
        grade = "D"
    else:
        grade = "F"

    # Output: display result
    print("\n=== Result ===")
    print("Student Name:", student_name)
    print("Marks:", marks)
    print("Grade:", grade)

    if grade == "F":
        print("Status: Fail")
    else:
        print("Status: Pass")
