from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.appointment import AppointmentCreate
from app.core.dependencies import patient_only
from app.db.session import get_db
from app.services.appointment_service import book_appointment

router = APIRouter(prefix="/appointments", tags=["Appointments"])


@router.post("")
def create_appointment(
    req: AppointmentCreate,
    db: Session = Depends(get_db),
    patient=Depends(patient_only)
):
    return book_appointment(
        db,
        req.doctor_id,
        patient.id,
        req.start_time,
        req.end_time
    )