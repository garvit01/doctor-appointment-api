from sqlalchemy.orm import Session
from app.db.models import Appointment


def has_conflict(db: Session, doctor_id, start, end):
    return db.query(Appointment).filter(
        Appointment.doctor_id == doctor_id,
        Appointment.start_time < end,
        Appointment.end_time > start
    ).first()


def create_appointment(db: Session, doctor_id, patient_id, start, end):
    appt = Appointment(
        doctor_id=doctor_id,
        patient_id=patient_id,
        start_time=start,
        end_time=end
    )
    db.add(appt)
    db.commit()
    return appt