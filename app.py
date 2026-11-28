from flask import Flask, render_template, request
import sqlite3
from recommendation import get_recommendations

app = Flask(__name__)


# Create Database
def create_database():
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            qualification TEXT,
            percentage REAL,
            skills TEXT,
            interest TEXT,
            preferred_course TEXT,
            career_goal TEXT,
            school_sports_experience TEXT
        )
    """)

    conn.commit()
    conn.close()


create_database()


# Home Page
@app.route("/")
def home():
    return render_template("profile.html")


# Student Profile
@app.route("/profile", methods=["POST"])
def profile():

    name = request.form["name"]
    qualification = request.form["qualification"]
    percentage = request.form["percentage"]
    skills = request.form["skills"]
    interest = request.form["interest"]
    preferred_course = request.form["preferred_course"]
    career_goal = request.form["career_goal"]

    school_sports_experience = request.form.get(
        "school_sports_experience", ""
    )

    data = (
        name, qualification, percentage, skills,
        interest, preferred_course, career_goal,
        school_sports_experience
    )

    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students
        (name, qualification, percentage, skills, interest,
         preferred_course, career_goal, school_sports_experience)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()

    # Generate Recommendations
    recommendations = get_recommendations(
        interest,
        skills,
        preferred_course,
        career_goal
    )

    return render_template(
        "recommendations.html",
        name=name,
        recommendations=recommendations
    )


if __name__ == "__main__":
    app.run(debug=True)