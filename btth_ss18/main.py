from module import CousreModule,StudentModle,EnrollmentModule, DepartmentModule
from schemas import CourseCreate, StudentRespone,DepartmentCreate,EnrollmentCreate,EnrollmentRespone
from routes import student_router
from database import *
from fastapi import FastAPI

Base.metadata.create_all(bind=engine)

app =FastAPI()

app.include_router(student_router)






