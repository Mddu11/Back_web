from fastapi import FastAPI
from database import Base, engine, SessionLocal
from crud import StudentRepository
from load_data import load_students_from_csv

app = FastAPI()

Base.metadata.create_all(bind=engine)

repo = StudentRepository()


@app.get("/load")
def load_data():
    load_students_from_csv("students.csv")
    return {"message": "Data loaded"}


@app.get("/students/faculty/{faculty}")
def students_by_faculty(faculty: str):
    db = SessionLocal()
    students = repo.get_students_by_faculty(db, faculty)
    db.close()
    return students


@app.get("/courses")
def unique_courses():
    db = SessionLocal()
    courses = repo.get_unique_courses(db)
    db.close()
    return courses


@app.get("/students/low_grade/{course}")
def students_low_grade(course: str):
    db = SessionLocal()
    students = repo.get_students_low_grade(db, course)
    db.close()
    return students


@app.get("/faculty/average/{faculty}")
def average_grade(faculty: str):
    db = SessionLocal()
    avg = repo.get_average_grade_by_faculty(db, faculty)
    db.close()
    return {"faculty": faculty, "average_grade": avg}