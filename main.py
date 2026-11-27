from fastapi import FastAPI
from routers import student_controller
from model import student, subject
from db import engine, base

base.metadata.create_all(bind= engine)


app = FastAPI(title = "Student Management System")
app.include_router(student_controller.router)


