from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        no_of_courses = int(request.form["courses"])
        credit_hours = []
        results = []

        for i in range(no_of_courses):
            ch = int(request.form.get(f"ch_{i}"))
            marks = int(request.form.get(f"marks_{i}"))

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

        semester_gpa = sum(results) / sum(credit_hours)

        prev_gpa = float(request.form["prev_gpa"])
        prev_ch = float(request.form["prev_ch"])

        cgpa = (sum(results) + (prev_gpa * prev_ch)) / (sum(credit_hours) + prev_ch)

        return render_template("index.html", gpa=round(semester_gpa, 2), cgpa=round(cgpa, 2))

    return render_template("index.html", gpa=None, cgpa=None)

if __name__ == "__main__":
    app.run(debug=True)
