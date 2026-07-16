from sqlalchemy.orm import Session,joinedload
from module import StudentModle
from fastapi import HTTPException,status


def get_by_id(student_id: int, db: Session):
    student = db.query(StudentModle).options(joinedload(StudentModle.courses),joinedload(StudentModle.department)).filter(student_id == StudentModle.id).first()
    if not student:
        raise HTTPException(
            status_code= status.HTTP_404_NOT_FOUND,
            detail='k tim thay id'
        )
    return {
        'id': student.id,
        'full_name': student.full_name,
        'status': student.status,
        'department':student.department,
        'course': student.courses
    }

