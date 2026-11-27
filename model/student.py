from db import base
from sqlalchemy import Column, Integer, String

class Student(base):
    __tablename__ = "students"

    id = Column(Integer, primary_key= True, index= True)
    name = Column(String(100))
    age = Column(Integer)
    email = Column(String(100))
    roll = Column(Integer, unique= True)
    session = Column(String(10)) 
    