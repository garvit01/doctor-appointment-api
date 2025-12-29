from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.dependencies import doctor_only
from app.db.session import get_db
from app.repositories.availability_repo import create_availability, get_by_doctor
from app.repositories.user_repo import get_all_doctors
from app.schemas.availability import AvailabilityCreate

router = APIRouter(prefix="/doctors", tags=["Doctors"])


@router.get("")
def list_doctors(db: Session = Depends(get_db)):
    return get_all_doctors(db)

@router.post("/availability")
def set_availability(
    req: AvailabilityCreate,
    db: Session = Depends(get_db),
    doctor=Depends(doctor_only)
):
    return create_availability(
        db,
        doctor.id,
        req.start_time,
        req.end_time
    )

@router.get("/{doctor_id}/availability")
def get_doctor_availability(
    doctor_id: int,
    db: Session = Depends(get_db)
):
    return get_by_doctor(db, doctor_id)

