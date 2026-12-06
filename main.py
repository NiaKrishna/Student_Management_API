from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management API")


# Dependency: one DB session per request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def get_student_or_404(db: Session, student_id: int) -> models.Student:
    student = db.query(models.Student).filter(models.Student.id == student_id).first()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student


def get_class_or_404(db: Session, class_id: int) -> models.ClassInfo:
    db_class = db.query(models.ClassInfo).filter(models.ClassInfo.id == class_id).first()
    if not db_class:
        raise HTTPException(status_code=404, detail="Class not found")
    return db_class


@app.get("/")
def read_root():
    return {"message": "Student Management API is running. See /docs for the endpoints."}


# ---------------- STUDENTS ----------------

# 1. Create student
@app.post("/students/", response_model=schemas.StudentOut)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):
    db_student = models.Student(**student.model_dump())
    db.add(db_student)
    db.commit()
    db.refresh(db_student)
    return db_student


# Get all students
@app.get("/students/", response_model=list[schemas.StudentOut])
def get_students(db: Session = Depends(get_db)):
    return db.query(models.Student).all()


# 2. Update student
@app.put("/students/{student_id}", response_model=schemas.StudentOut)
def update_student(student_id: int, updated_student: schemas.StudentCreate, db: Session = Depends(get_db)):
    student = get_student_or_404(db, student_id)
    for key, value in updated_student.model_dump().items():
        setattr(student, key, value)
    db.commit()
    db.refresh(student)
    return student


# 3. Delete student (also removes their class registrations)
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = get_student_or_404(db, student_id)
    db.query(models.StudentClass).filter(models.StudentClass.student_id == student_id).delete()
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully"}


# ---------------- CLASSES ----------------

# 4. Create class information
@app.post("/classes/", response_model=schemas.ClassOut)
def create_class(classinfo: schemas.ClassCreate, db: Session = Depends(get_db)):
    existing = db.query(models.ClassInfo).filter(models.ClassInfo.class_name == classinfo.class_name).first()
    if existing:
        raise HTTPException(status_code=400, detail="A class with this name already exists")
    db_class = models.ClassInfo(**classinfo.model_dump())
    db.add(db_class)
    db.commit()
    db.refresh(db_class)
    return db_class


# Get all classes
@app.get("/classes/", response_model=list[schemas.ClassOut])
def get_classes(db: Session = Depends(get_db)):
    return db.query(models.ClassInfo).all()


# 5. Update class information
@app.put("/classes/{class_id}", response_model=schemas.ClassOut)
def update_class(class_id: int, updated_class: schemas.ClassCreate, db: Session = Depends(get_db)):
    db_class = get_class_or_404(db, class_id)
    clash = (
        db.query(models.ClassInfo)
        .filter(models.ClassInfo.class_name == updated_class.class_name, models.ClassInfo.id != class_id)
        .first()
    )
    if clash:
        raise HTTPException(status_code=400, detail="A class with this name already exists")
    for key, value in updated_class.model_dump().items():
        setattr(db_class, key, value)
    db.commit()
    db.refresh(db_class)
    return db_class


# 6. Delete class information (also removes its registrations)
@app.delete("/classes/{class_id}")
def delete_class(class_id: int, db: Session = Depends(get_db)):
    db_class = get_class_or_404(db, class_id)
    db.query(models.StudentClass).filter(models.StudentClass.class_id == class_id).delete()
    db.delete(db_class)
    db.commit()
    return {"message": "Class deleted successfully"}


# ---------------- REGISTRATION ----------------

# 7. Register a student to a class
@app.post("/register/", response_model=schemas.StudentClassOut)
def register_student_to_class(data: schemas.StudentClassCreate, db: Session = Depends(get_db)):
    student = get_student_or_404(db, data.student_id)

    class_ = db.query(models.ClassInfo).filter(models.ClassInfo.class_name == data.class_name).first()
    if not class_:
        raise HTTPException(status_code=404, detail="Class not found")

    already = (
        db.query(models.StudentClass)
        .filter(models.StudentClass.student_id == student.id, models.StudentClass.class_id == class_.id)
        .first()
    )
    if already:
        raise HTTPException(status_code=409, detail="Student is already registered for this class")

    registration = models.StudentClass(student_id=student.id, class_id=class_.id)
    db.add(registration)
    db.commit()
    db.refresh(registration)

    return {"id": registration.id, "student_id": student.id, "class_name": class_.class_name}


# 8. List students registered for a class
@app.get("/classes/{class_id}/students/", response_model=list[schemas.StudentOut])
def get_students_in_class(class_id: int, db: Session = Depends(get_db)):
    get_class_or_404(db, class_id)
    return (
        db.query(models.Student)
        .join(models.StudentClass, models.StudentClass.student_id == models.Student.id)
        .filter(models.StudentClass.class_id == class_id)
        .all()
    )
