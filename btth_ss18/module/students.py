from database import Base
from sqlalchemy import Column, String,Integer,ForeignKey
from sqlalchemy.orm import relationship

class StudentModle(Base):
    __tablename__ = 'students'

    id= Column(Integer,primary_key= True)
    full_name=Column(String(50),nullable= False)
    status = Column(String(50),default= 'ACTIVE',nullable= False)
    department_id = Column(Integer,ForeignKey('departments.id'))


    department = relationship('DepartmentModule',back_populates='students')
    courses= relationship(
        "CousreModule",
        secondary='enrollments',
        back_populates='students'
    )
    

