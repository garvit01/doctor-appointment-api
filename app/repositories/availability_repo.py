from sqlalchemy.orm import Session
from app.db.models import Availability


def create_availability(db: Session, doctor_id: int, start, end):
    availability = Availability(
        doctor_id=doctor_id,
        start_time=start,
        end_time=end
    )
    db.add(availability)
    db.commit()
    return availability


def get_by_doctor(db: Session, doctor_id: int):
    return db.query(Availability).filter(
        Availability.doctor_id == doctor_id
    ).all()