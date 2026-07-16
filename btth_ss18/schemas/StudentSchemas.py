from pydantic import BaseModel
from .departmentSchemas import DepartmentCreate
from.courseSchemas import CourseCreate

class StudentRespone(BaseModel):
    id: int
    full_name: str
    status: str
    department: DepartmentCreate
    course: list[CourseCreate]
    

