from fastapi import APIRouter, status
from typing import Optional
from app.schemas.students import Student
from app.services.students_services import StudentServices


students_router = APIRouter()


# register students
@students_router.post("/", status_code=status.HTTP_201_CREATED)
def register_student(student_data: Student):
    students = StudentServices.register_student(student_data)

    return  {"message": "Student registered successfully", "data": students}
    

# get student with name
@students_router.get("/")
def get_students(name: Optional[str] = None):
    student = StudentServices.get_students(name)

    if not student:
        return {"message": "Student not found", "data": []}
    
    return {"message": "Student found", "data": student}
