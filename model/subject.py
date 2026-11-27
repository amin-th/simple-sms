
from db import base
from sqlalchemy import Column, Integer, String

class Subject(base):
    __tablename__ = "subjects"

    id = Column(Integer, primary_key= True)
    student_roll = Column(Integer, unique= True)
    english_score = Column(Integer)
    math_score = Column(Integer)
    history_score = Column(Integer)
