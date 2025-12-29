from sqlalchemy import Column, Integer, String, Enum, ForeignKey, DateTime
from app.db.base import Base
from enum import Enum as PyEnum
import datetime

class UserRole(str, PyEnum):
    DOCTOR = "DOCTOR"
    PATIENT = "PATIENT"

class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True)
    password_hash = Column(String(255))
    role = Column(Enum(UserRole))
    name = Column(String(255))

class Availability(Base):
    __tablename__ = "availability"
    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer, ForeignKey("user.id"))
    start_time = Column(DateTime)
    end_time = Column(DateTime)

class Appointment(Base):
    __tablename__ = "appointments"
    id = Column(Integer, primary_key=True)
    doctor_id = Column(Integer, ForeignKey("user.id"))
    patient_id = Column(Integer, ForeignKey("user.id"))
    start_time = Column(DateTime)
    end_time = Column(DateTime)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)