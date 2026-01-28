def calculate_gpa(courses, prev_gpa, prev_ch):
    total_points = 0
    total_ch = 0

    for ch, marks in courses:
        if marks > 85:
            gp = 4.0
        elif marks > 80:
            gp = 3.7
        elif marks > 75:
            gp = 3.3
        elif marks > 70:
            gp = 3.0
        elif marks > 65:
            gp = 2.7
        elif marks > 60:
            gp = 2.3
        elif marks > 55:
            gp = 2.0
        elif marks > 50:
            gp = 1.7
        else:
            gp = 0.0

        total_points += ch * gp
        total_ch += ch

    semester_gpa = total_points / total_ch
    cgpa = (total_points + (prev_gpa * prev_ch)) / (total_ch + prev_ch)

    return round(semester_gpa, 2), round(cgpa, 2)


if __name__ == "__main__":
    courses = [(3, 88), (4, 76), (3, 69)]
    prev_gpa = 3.2
    prev_ch = 30

    gpa, cgpa = calculate_gpa(courses, prev_gpa, prev_ch)

    with open("gpa_report.txt", "w") as f:
        f.write(f"Semester GPA: {gpa}\n")
        f.write(f"CGPA: {cgpa}\n")
