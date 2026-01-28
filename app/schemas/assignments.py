from pydantic import BaseModel
from typing import List

class Assignment(BaseModel):
    id: int
    student_name: str
    subject: str
    description: str
    filename: str 
    comments: List[str] = []




