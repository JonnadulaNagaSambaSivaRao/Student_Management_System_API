from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
from database import engine, SessionLocal

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Student Management System API")


# Database Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home
@app.get("/")
def home():
    return {"message": "Welcome to Student Management System API"}


# Create Student
@app.post("/students/", response_model=schemas.StudentResponse)
def create_student(student: schemas.StudentCreate, db: Session = Depends(get_db)):

    existing = db.query(models.Student).filter(
        models.Student.email == student.email
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Email already exists")

    new_student = models.Student(
        name=student.name,
        age=student.age,
        course=student.course,
        email=student.email
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student


# Get All Students
@app.get("/students")
def get_students(db: Session = Depends(get_db)):
    return db.query(models.Student).all()


# Get Student by ID
@app.get("/students/{student_id}")
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return student


# Update Student
@app.put("/students/{student_id}")
def update_student(student_id: int, data: schemas.StudentCreate, db: Session = Depends(get_db)):

    student = db.query(models.Student).filter(
        models.Student.id == student_id
    ).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    student.name = data.name
    student.age = data.age
    student.course = data.course
    student.email = data.email

    db.commit()
    db.refresh(student)

    return student


# Delete One Student
@app.delete("/students/{student_id}")
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(models.Student).filter(models.Student.id == student_id).first()

    if student is None:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {
        "message": f"Student with ID {student_id} deleted successfully"
    }


# Delete All Students
@app.delete("/students/delete/all")
def delete_all_students(db: Session = Depends(get_db)):
    deleted = db.query(models.Student).delete()
    db.commit()

    return {
        "message": f"{deleted} student(s) deleted successfully"
    }