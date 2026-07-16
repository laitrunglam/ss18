from pydantic import BaseModel

class DepartmentCreate(BaseModel):
    id: int
    name: str