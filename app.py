
from flask import Flask, render_template, request, redirect, url_for
from markupsafe import escape

app = Flask(__name__)

# Sample student data
students = [
    {
        "id": 1001,
        "name": "Rahul Sharma",
        "email": "rahul@example.com",
        "course": "Computer Science",
        "year": "3rd Year"
    },
    {
        "id": 1002,
        "name": "Priya Patel",
        "email": "priya@example.com",
        "course": "Information Technology",
        "year": "2nd Year"
    },
    {
        "id": 1003,
        "name": "Amit Verma",
        "email": "amit@example.com",
        "course": "Mechanical",
        "year": "4th Year"
    },
    {
        "id": 1004,
        "name": "Sneha Gupta",
        "email": "sneha@example.com",
        "course": "Electronics",
        "year": "1st Year"
    },
    {
        "id": 1005,
        "name": "Vikas Jain",
        "email": "vikas@example.com",
        "course": "Commerce",
        "year": "2nd Year"
    }
]


@app.route("/")
def home():
    search = request.args.get("search", "").strip()

    filtered_students = [
        student for student in students
        if search.lower() in student["name"].lower()
        or search.lower() in student["email"].lower()
        or search.lower() in student["course"].lower()
    ]

    departments = set(
        student["course"] for student in students
    )

    return render_template(
        "index.html",
        students=filtered_students,
        departments=departments,
        search=search,
        message=request.args.get("message", "")
    )


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    course = request.form.get("course", "").strip()
    year = request.form.get("year", "").strip()

    allowed_courses = [
        "Computer Science",
        "Information Technology",
        "Mechanical",
        "Electronics",
        "Commerce"
    ]

    allowed_years = [
        "1st Year",
        "2nd Year",
        "3rd Year",
        "4th Year"
    ]

    if not name or not email or course not in allowed_courses or year not in allowed_years:
        return redirect(url_for("home", message="Invalid student details."))

    if any(s["email"].lower() == email for s in students):
        return redirect(url_for("home", message="Email already registered."))

    new_student = {
        "id": max([s["id"] for s in students], default=1000) + 1,
        "name": name,
        "email": email,
        "course": course,
        "year": year
    }

    students.append(new_student)

    return redirect(url_for("home", message="Student added successfully!"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    global students

    students = [
        student for student in students
        if student["id"] != student_id
    ]

    return redirect(url_for("home", message="Student deleted successfully!"))


@app.route("/health")
def health():
    return {"status": "healthy"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
