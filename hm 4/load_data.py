import pandas as pd
from database import SessionLocal
from crud import StudentRepository

repo = StudentRepository()

def load_students_from_csv(file_path: str):

    db = SessionLocal()

    df = pd.read_csv(file_path)

    for _, row in df.iterrows():

        student_data = {
            "last_name": row["Фамилия"],
            "first_name": row["Имя"],
            "faculty": row["Факультет"],
            "course": row["Курс"],
            "grade": int(row["Оценка"])
        }

        repo.add_student(db, student_data)

    db.close()