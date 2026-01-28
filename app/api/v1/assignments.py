from fastapi import APIRouter, status, Form, UploadFile, File, HTTPException, status
from typing import Annotated
from app.services.assignments_services import AssignmentServices
from app.schemas.assignments import Assignment



assignment_router = APIRouter()

# post an assignment
@assignment_router.post("/", status_code=status.HTTP_201_CREATED)
def submit_assignment(
    student_name: Annotated[str, Form()],
    subject: Annotated[str, Form()],
    description: Annotated[str, Form()],
    file: Annotated[UploadFile, File(description = "Upload pdf files only")]
):
    
    assignment_data = Assignment(
        id = 0,
        student_name = student_name,
        subject = subject,
        description = description,
        filename = file.filename
    )
     
    submit = AssignmentServices.submit_assignment(assignment_data)


    return {"message": "Assignment submitted successfully", "data": submit}


# get all assignments
@assignment_router.get("/", status_code=status.HTTP_200_OK)
def get_all_assignments():
    assignments = AssignmentServices.get_all_assignments()

    if not assignments:
        raise HTTPException(status_code=404, detail= "Assignment not found")
    
    return {"message": "All assignments retrieved", "data": assignments}


# get all assignments with optional fields
# @assignment_router.get("/")
# def get_assignments(student_name: Optional[str] = None, subject: Optional[str] = None):
#     assignments = AssignmentServices.get_assignments(student_name, subject)

#     if student_name and not assignments:
#         return {"message": "Assignment not found", "data": []}

#     if subject and not assignments:
#         return {"message": "Assignemnt not found", "data": []}

#     return {"message": "Assignments Found", "data": assignments}

# get assignment from a specific student
@assignment_router.get("/students/{name}/assignments/")
def get_assignment_by_name(name: str):
    assignment = AssignmentServices.get_assignment_by_name(name)

    if not assignment:
        raise HTTPException(status_code=404, detail= "Assignment not found")
    
    return {"message": "Assignment retrieved successfully", "data": assignment}


@assignment_router.post("/{assignment_id}/comment")
def add_comment(
    assignment_id: int, 
    teacher_name: Annotated[str, Form()], 
    comments: Annotated[str, Form()]
):
    updated_assignment = AssignmentServices.add_comment(
        assignment_id,
        teacher_name,
        comments
    )

    if not updated_assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    
    
    return {"message": "Comment added successfully", "data": updated_assignment}
    

    



