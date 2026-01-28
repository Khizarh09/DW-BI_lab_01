import tkinter as tk
from tkinter import messagebox

def calculate():
    try:
        total_points = 0
        total_ch = 0

        for i in range(int(course_count.get())):
            ch = int(ch_entries[i].get())
            marks = int(mark_entries[i].get())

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

        prev_gpa_val = float(prev_gpa.get())
        prev_ch_val = float(prev_ch.get())

        cgpa = (total_points + (prev_gpa_val * prev_ch_val)) / (total_ch + prev_ch_val)

        result_label.config(text=f"Semester GPA: {round(semester_gpa,2)}   CGPA: {round(cgpa,2)}")

    except:
        messagebox.showerror("Error", "Please enter valid numbers")

def generate_fields():
    for widget in course_frame.winfo_children():
        widget.destroy()

    ch_entries.clear()
    mark_entries.clear()

    n = int(course_count.get())

    for i in range(n):
        tk.Label(course_frame, text=f"Course {i+1} Credit Hours").grid(row=i, column=0)
        ch_entry = tk.Entry(course_frame)
        ch_entry.grid(row=i, column=1)

        tk.Label(course_frame, text="Marks").grid(row=i, column=2)
        mark_entry = tk.Entry(course_frame)
        mark_entry.grid(row=i, column=3)

        ch_entries.append(ch_entry)
        mark_entries.append(mark_entry)

root = tk.Tk()
root.title("GPA & CGPA Calculator")
root.geometry("500x600")

tk.Label(root, text="Number of Courses").pack()
course_count = tk.Entry(root)
course_count.pack()

tk.Button(root, text="Generate Course Fields", command=generate_fields).pack(pady=5)

course_frame = tk.Frame(root)
course_frame.pack()

tk.Label(root, text="Previous GPA").pack()
prev_gpa = tk.Entry(root)
prev_gpa.pack()

tk.Label(root, text="Previous Credit Hours").pack()
prev_ch = tk.Entry(root)
prev_ch.pack()

tk.Button(root, text="Calculate GPA", command=calculate, bg="green", fg="white").pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack(pady=10)

ch_entries = []
mark_entries = []

root.mainloop()
