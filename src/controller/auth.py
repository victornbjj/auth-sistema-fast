from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database.db import get_db
from src.schemas.user import UserCreate, UserResponde
from src.service import auth_service
from src.exeptions.exception import credentials_exception 


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register", response_model=UserResponde)
def register(data: UserCreate, db: Session = Depends(get_db)):
    return auth_service.register_user(db, data)



@router.post("/login")
def login(data: UserCreate, db: Session = Depends(get_db)):
    token = auth_service.authenticate_user(db, data.email, data.password)
    if not token: 
        raise credentials_exception
    return{"access_token": token, "token_type": "bearer"}
    
