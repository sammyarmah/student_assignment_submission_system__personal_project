from app.schemas.assignments import Assignment
from app.core.assignments_db import assignments_db



class AssignmentServices:
    @staticmethod
    def submit_assignment(assignment_in: Assignment):
        assignment_id = len(assignments_db) + 1

        new_assignment = Assignment(
            id = assignment_id,
            student_name = assignment_in.student_name,
            subject = assignment_in.subject,
            description = assignment_in.description,
            filename = assignment_in.filename
        )

        assignments_db[assignment_id] = new_assignment

        return new_assignment
    

    @staticmethod
    def get_all_assignments():
        return list(assignments_db.values())
    

    # @staticmethod
    # def get_assignments(student_name: Optional[str] = None, subject: Optional[str] = None):
        
    #     if not student_name and not subject:
    #         return list(assignments_db.values())
        
    #     assignment_list = []

    #     if student_name:
    #         for assignment in assignments_db.values():
    #             if assignment.student_name == student_name:
    #                 assignment_list.append(assignment)

    #     for assignment in assignments_db.values():
    #         if assignment.subject == subject:
    #             assignment_list.append(assignment)

    #     return assignment_list
    

    @staticmethod
    def get_assignment_by_name(name:str):
        assignment_list = []

        for assignment in assignments_db.values():
            if assignment.student_name == name:
                assignment_list.append(assignment)
        
        return assignment_list
    

    @staticmethod
    def add_comment(assignment_id: int, teacher_name: str, comments):
        assignment = assignments_db.get(assignment_id)

        if not assignment:
            return None
        
        full_comment = f"Comment from {teacher_name}. Comment: {comments}"
        assignment.comments.append(full_comment)

        return assignment









