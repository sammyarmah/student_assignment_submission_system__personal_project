from app.schemas.teachers import Teacher
from app.core.teachers_db import teacher_db
from typing import Optional
from fastapi import HTTPException


class TeacherServices:
    @staticmethod
    def register_teacher(teacher_data: Teacher):
        
        if teacher_data.name and teacher_data.subject in teacher_db:
            raise HTTPException(status_code=400, detail="Teacher already exists")
        
        new_teacher = Teacher(
            name = teacher_data.name,
            email = teacher_data.email,
            subject = teacher_data.subject
        )
        teacher_db[teacher_data.name] = new_teacher

        return new_teacher
    
    @staticmethod
    def get_teacher(name: Optional[str]=None, subject: Optional[str]=None):

        if not name and not subject:
            return list(teacher_db.values())
        
        teachers_list = []

        if name:
            for teacher in teacher_db.values():
                if teacher.name == name:
                    teachers_list.append(teacher)
        
        if subject:
            for teacher in teacher_db.values():
                if teacher.subject == subject:
                    teachers_list.append(teacher)
                
        return teachers_list
    
    
    @staticmethod
    def delete_teacher(name):
        teacher = teacher_db.get(name)

        if not teacher:
            raise HTTPException(status_code=400, detail="Teacher not found")
        
        del teacher_db[name]