from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "secret123"

db = mysql.connector.connect(
    host="localhost",
    user="flaskuser",
    password="1234",
    database="rms"
)
cursor = db.cursor(dictionary=True)

@app.route("/")
def home():
    if "admin" in session:
        cursor.execute("SELECT COUNT(*) AS total FROM students")
        total = cursor.fetchone()["total"]
        cursor.execute("SELECT COUNT(*) AS m FROM students WHERE gender='Male'")
        male = cursor.fetchone()["m"]
        cursor.execute("SELECT COUNT(*) AS f FROM students WHERE gender='Female'")
        female = cursor.fetchone()["f"]
        return render_template("dashboard.html", title="Dashboard",
                               total_students=total, male=male, female=female)
    return redirect("/login")

@app.route("/login", methods=["GET","POST"])
def login():
    error = None
    if request.method == "POST":
        if request.form["username"] == "admin" and request.form["password"] =="admin":
            session["admin"] = True
            return redirect("/")
        else:
            error = "Invalid credentials"
    return render_template("login.html", title="Login", error=error)

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

@app.route("/students")
def students():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    return render_template("students.html", title="Students", students=data)

@app.route("/add-student", methods=["GET","POST"])
def add_student():
    if request.method == "POST":
        name = request.form["name"]
        dept = request.form["department"]
        dob = request.form["dob"]
        cursor.execute("INSERT INTO students(name, department, dob) VALUES (%s, %s, %s)",
                       (name, dept, dob))
        db.commit()
        return redirect("/students")
    return render_template("add_student.html", title="Add Student")

if __name__ == "__main__":
    app.run(debug=True)
