from fastapi import APIRouter, status, HTTPException
from app.schemas.teachers import Teacher
from app.services.teachers_services import TeacherServices
from app.core.teachers_db import teacher_db
from typing import Optional

teachers_router = APIRouter()

# register new teachers
@teachers_router.post("/", status_code=status.HTTP_201_CREATED)
def register_teacher(teacher_data: Teacher):
    new_teacher = TeacherServices.register_teacher(teacher_data)

    return {"message": "Registration successful", "data": new_teacher}

# get teachers by name or subject
@teachers_router.get("/")
def get_teacher(name: Optional[str]=None, subject: Optional[str]=None):
    teacher = TeacherServices.get_teacher(name, subject)

    if not teacher:
        return {"message": "Teacher not found", "data": []}

    return {"message": "Teacher found", "data": teacher}


# delete teacher
@teachers_router.delete("/{name}", status_code=status.HTTP_200_OK)
def delete_teacher(name:str):
    TeacherServices.delete_teacher(name)

    return {"message":"Teacher deleted successfully"}