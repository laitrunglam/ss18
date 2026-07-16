from fastapi import APIRouter,status,Depends
from schemas import StudentRespone
from sqlalchemy.orm import Session
from database import get_db
from service import get_by_id

router = APIRouter(prefix='/students',tags=['Students'])

@router.get('/{student_id}',response_model=StudentRespone,status_code=status.HTTP_200_OK)
def get_student_id(student_id: int, db:Session=Depends(get_db)):
    return get_by_id(student_id,db)