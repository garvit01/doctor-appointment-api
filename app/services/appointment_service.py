from fastapi import HTTPException
from app.repositories import appointment_repo


def book_appointment(db, doctor_id, patient_id, start, end):
    conflict = appointment_repo.has_conflict(db, doctor_id, start, end)
    if conflict:
        raise HTTPException(
            status_code=400,
            detail="Doctor is already booked for this time slot"
        )

    return appointment_repo.create_appointment(
        db, doctor_id, patient_id, start, end
    )