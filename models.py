from sqlalchemy import Column, Integer, String
from database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, index=True)
    job_title = Column(String)
    department = Column(String)
    salary = Column(Integer)

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    date = Column(String, index=True)
    check_in_time = Column(String, nullable=True)
    check_out_time = Column(String, nullable=True)
    status = Column(String)

class Activity(Base):
    __tablename__ = "activities"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(String)
    icon = Column(String) # person_add, login, logout, etc.
    timestamp = Column(String)

