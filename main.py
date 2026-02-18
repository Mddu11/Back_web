from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, validator
from datetime import date
import re
import json
import os

app = FastAPI()

# папка для сохранения
DATA_FILE = "subscribers.json"


# модель Pydantic
class Subscriber(BaseModel):
    last_name: str
    first_name: str
    birth_date: date
    phone: str
    email: EmailStr

    # валидатор фамилии
    @validator("last_name")
    def validate_last_name(cls, value):
        if not re.fullmatch(r"[А-ЯЁ][а-яё]+", value):
            raise ValueError(
                "Фамилия должна быть на кириллице и начинаться с заглавной буквы"
            )
        return value

    # валидатор имени
    @validator("first_name")
    def validate_first_name(cls, value):
        if not re.fullmatch(r"[А-ЯЁ][а-яё]+", value):
            raise ValueError(
                "Имя должно быть на кириллице и начинаться с заглавной буквы"
            )
        return value

    # валидатор телефона
    @validator("phone")
    def validate_phone(cls, value):
        if not re.fullmatch(r"\+?\d{10,15}", value):
            raise ValueError(
                "Телефон должен содержать только цифры и может начинаться с +"
            )
        return value


# функция сохранения в json
def save_to_file(data):
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            existing = json.load(f)
    else:
        existing = []

    existing.append(data)

    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, indent=4)


# эндпоинт
@app.post("/subscriber")
def create_subscriber(subscriber: Subscriber):
    save_to_file(subscriber.dict())
    return {
        "message": "Данные успешно сохранены",
        "data": subscriber
    }
