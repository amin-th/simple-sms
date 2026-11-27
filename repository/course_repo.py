from sqlalchemy import delete

from db import session_local
from model.subject import Subject

class CourseRepository:
    def __init__(self):
        self.connection = session_local()
    

    def add_subject_score(self, subject: Subject):
        self.connection.add(subject)
        self.connection.commit()

    def get_course_by_id(self, roll: int):
        course_score = self.connection.query(Subject).filter(Subject.student_roll == roll).first()
        return course_score

    def delete_subject_score(self, student_roll: int):
        stmt = delete(Subject).where(Subject.student_roll == student_roll)
        self.connection.execute(stmt)
        self.connection.commit()

    def update_subject_score(self, subject: Subject):
        self.connection.merge(subject)
        self.connection.commit()
    



