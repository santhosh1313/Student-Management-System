from flask import Flask, render_template, request, redirect, url_for, flash
import validator
import file_handler
from student import Student

app = Flask(__name__)
app.secret_key = "replace-with-a-random-secret-key"

@app.route("/")
def home():
    return redirect(url_for("view_students"))   # was: add_student

@app.route("/add", methods=["GET", "POST"])
def add_student():
    if request.method == "POST":
        try:
            student_id = validator.validate_student_id(request.form["student_id"])
            name = validator.validate_name(request.form["name"])
            age = validator.validate_age(request.form["age"])
            email = validator.validate_email(request.form["email"])
            course = validator.validate_course(request.form["course"])

            student = Student(student_id, name, age, email, course)

            if file_handler.save_student_record(student):
                flash("Student record saved successfully!", "success")
                return redirect(url_for("add_student"))
        except ValueError as e:
            flash(str(e), "danger")

    return render_template("add_student.html")

@app.route("/view")
def view_students():
    query = request.args.get("q", "").strip().lower()
    students = file_handler.get_all_students()

    if query:
        students = [
            s for s in students
            if any(query in str(value).lower() for value in s.values())
        ]

    return render_template("view_students.html", students=students, query=query)

if __name__ == "__main__":
    app.run(debug=True)