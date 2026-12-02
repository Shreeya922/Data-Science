
# Q3: Exam Result with Grade System
# Calculate grades and GPA for five subjects.

subjects = ["Nepali", "English", "Maths", "Science", "Computer"]

total_points = 0
ng_count = 0

for subject in subjects:
    marks = float(input(f"{subject} marks: "))

    if marks >= 90:
        grade = "A+"
        point = 4.0
    elif marks >= 80:
        grade = "A"
        point = 3.6
    elif marks >= 70:
        grade = "B+"
        point = 3.2
    elif marks >= 60:
        grade = "B"
        point = 2.8
    elif marks >= 50:
        grade = "C+"
        point = 2.4
    elif marks >= 40:
        grade = "C"
        point = 2.0
    elif marks >= 35:
        grade = "D"
        point = 1.6
    else:
        grade = "NG"
        point = 0.0
        ng_count += 1

    total_points += point

    print(f"{subject} grade {grade} point {point}")

gpa = total_points / len(subjects)

if ng_count > 0:
    print(f"Not Graded in {ng_count} subject(s)")
else:
    if gpa >= 3.6:
        overall_grade = "A+"
    elif gpa >= 3.2:
        overall_grade = "A"
    elif gpa >= 2.8:
        overall_grade = "B+"
    elif gpa >= 2.4:
        overall_grade = "B"
    elif gpa >= 2.0:
        overall_grade = "C+"
    elif gpa >= 1.6:
        overall_grade = "C"
    else:
        overall_grade = "D"

    print(f"GPA: {gpa:.2f}  Overall grade: {overall_grade}")