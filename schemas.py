from datetime import date
from typing import Optional

from pydantic import BaseModel, ConfigDict


# ---------- Students ----------
class StudentCreate(BaseModel):
    first_name: str
    middle_name: Optional[str] = None
    last_name: str
    age: int
    city: str


class StudentOut(StudentCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)


# ---------- Classes ----------
class ClassCreate(BaseModel):
    class_name: str
    description: Optional[str] = None
    start_date: date
    end_date: date
    number_of_hours: int


class ClassOut(ClassCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)


# ---------- Registration ----------
class StudentClassCreate(BaseModel):
    student_id: int
    class_name: str


class StudentClassOut(BaseModel):
    id: int
    student_id: int
    class_name: str
