from sqlalchemy import delete
from sqlalchemy.orm import Session
from model.student import Student 
from db import session_local

class StudentRepository:

    def __init__(self):
        self.connection = session_local()

    def get_all_students(self):
        return self.connection.query(Student).all()

    def create_student(self, student: Student):
        self.connection.add(student)
        self.connection.commit()

    def delete_student(self, student_roll: int):
        stmt = delete(Student).where(Student.roll == student_roll)
        self.connection.execute(stmt)
        self.connection.commit()

    def get_student_by_roll(self, roll: int):
        student = self.connection.query(Student).filter(Student.roll ==roll).first()
        return student

    def update_student(self, model: Student):
        self.connection.merge(model)
        self.connection.commit()

