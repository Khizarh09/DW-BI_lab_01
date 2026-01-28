import streamlit as st

st.title("GPA & CGPA Calculator")

no_of_courses = st.number_input("Enter number of courses", min_value=1, step=1)

credit_hours = []
results = []

st.subheader("Enter Course Details")

for i in range(int(no_of_courses)):
    st.markdown(f"### Course {i+1}")
    ch = st.number_input(f"Credit Hours for Course {i+1}", min_value=1, step=1, key=f"ch_{i}")
    marks = st.number_input(f"Marks for Course {i+1}", min_value=0, max_value=100, key=f"marks_{i}")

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

    credit_hours.append(ch)
    results.append(ch * gp)

st.subheader("Previous Academic Record")
prev_gpa = st.number_input("Previous GPA", min_value=0.0, max_value=4.0, step=0.01)
prev_ch = st.number_input("Previous Total Credit Hours", min_value=0.0, step=1.0)

if st.button("Calculate GPA"):
    semester_gpa = sum(results) / sum(credit_hours)
    cgpa = (sum(results) + (prev_gpa * prev_ch)) / (sum(credit_hours) + prev_ch)

    st.success(f"Semester GPA: {round(semester_gpa, 2)}")
    st.success(f"CGPA: {round(cgpa, 2)}")
