from sqlalchemy.orm import Session
from sqlalchemy import func
from models import Student


class StudentRepository:

    def add_student(self, db: Session, student_data: dict):
        student = Student(**student_data)
        db.add(student)
        db.commit()
        db.refresh(student)
        return student

    def get_students_by_faculty(self, db: Session, faculty: str):
        return db.query(Student).filter(Student.faculty == faculty).all()

    def get_unique_courses(self, db: Session):
        return db.query(Student.course).distinct().all()

    def get_students_low_grade(self, db: Session, course: str):
        return db.query(Student).filter(
            Student.course == course,
            Student.grade < 30
        ).all()

    def get_average_grade_by_faculty(self, db: Session, faculty: str):
        return db.query(func.avg(Student.grade)).filter(
            Student.faculty == faculty
        ).scalar()