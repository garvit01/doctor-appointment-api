from fastapi import FastAPI
from app.api import auth, doctors, appointments
from app.db.base import Base
from app.db.session import engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(auth.router)
app.include_router(doctors.router)
app.include_router(appointments.router)