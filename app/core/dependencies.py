from fastapi import Depends, HTTPException
from jose import jwt
from app.core.security import SECRET_KEY, ALGORITHM
from app.db.session import get_db
from app.db.models import User, UserRole
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    user_id = int(payload["sub"])
    return db.query(User).get(user_id)


def doctor_only(user=Depends(get_current_user)):
    if user.role != UserRole.DOCTOR:
        raise HTTPException(status_code=403)
    return user


def patient_only(user=Depends(get_current_user)):
    if user.role != UserRole.PATIENT:
        raise HTTPException(status_code=403)
    return user