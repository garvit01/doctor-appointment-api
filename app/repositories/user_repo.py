from sqlalchemy.orm import Session
from app.db.models import User, UserRole


def get_all_doctors(db: Session):
    return db.query(User).filter(User.role == UserRole.DOCTOR).all()