from app.schemas.students import Student
from app.core.students_db import students_db
from typing import Optional
from fastapi import HTTPException

class StudentServices:
    @staticmethod
    def register_student(student_data: Student):
        if student_data.name in students_db:
            raise HTTPException(status_code=400, detail="Student already exists")
        
        new_student  = Student(
            name = student_data.name,
            email = student_data.email
        )
        students_db[student_data.name] = new_student

        return new_student
    
    
    @staticmethod
    def get_students(name: Optional[str]= None):

        if not name:
            return list(students_db.values())

        student_list = []

        if name:
            for student in students_db.values():
                if student.name == name:
                    student_list.append(student)

        return student_list   