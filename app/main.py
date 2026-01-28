from fastapi import FastAPI
from app.api.v1.teachers import teachers_router
from app.api.v1.students import students_router
from app.api.v1.assignments import assignment_router

app = FastAPI()


app.include_router(teachers_router, prefix="/teachers", tags=["Teachers"])
app.include_router(students_router, prefix="/students", tags=["Students"])
app.include_router(assignment_router, prefix="/assignments", tags=["Assignments"])