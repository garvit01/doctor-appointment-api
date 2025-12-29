from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.auth import RegisterRequest, LoginRequest
from app.db.session import get_db
from app.db.models import User
from app.core.security import hash_password, verify_password, create_token

router = APIRouter(prefix="/auth")

@router.post("/register")
def register(req: RegisterRequest, db: Session = Depends(get_db)):
    user = User(
        email=req.email,
        password_hash=hash_password(req.password),
        role=req.role,
        name=req.name
    )
    db.add(user)
    db.commit()
    return {"message": "User registered"}

@router.post("/login")
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == req.email).first()
    if not user or not verify_password(req.password, user.password_hash):
        raise HTTPException(status_code=401)
    return {"access_token": create_token(user.id)}