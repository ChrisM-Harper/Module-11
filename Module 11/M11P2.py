# Christopher Monarrez M11P2

# Variables

def student_exam_calc(exam_1, exam_2, exam_3):
    all_points = (exam_1 + exam_2 + exam_3)
    avg = (all_points / 3)

    return all_points, avg


# Calculations

# User Inputs Last Name & All Exams
last_name = str(input("Enter Last Name: "))
exam_1 = float(input("Enter Student Exam 1 Score: "))
exam_2 = float(input("Enter Student Exam 2 Score: "))
exam_3 = float(input("Enter Student Exam 3 Score: "))

# Use Function
all_points, avg  = student_exam_calc(exam_1, exam_2, exam_3)

# Display
print()
print("Last Name: ", last_name)
print("Total Pts: ", all_points)
print("Average Exam Score: ", avg)
