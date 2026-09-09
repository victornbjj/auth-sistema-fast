from passlib.context import CryptContext
from sqlalchemy.orm import Session
from src.model.user import User
from src.schemas.user import UserCreate
from src.exeptions.exception import credentials_exception
from src.security.jwt_handler import create_acesss_token


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def register_user(db: Session, data :UserCreate) -> User:
   hashed = pwd_context.hash(data.password)
   user = User(email=data.email, hashed_password=hashed, username=data.username)
   db.add(user)
   db.commit()
   db.refresh(user)
   return user


def authenticate_user(db: Session, email: str, password: str) -> str | None:
   user = db.query(User).filter(User.email == email).first()
   if not user or not pwd_context.verify(password, user.hashed_password):
      raise credentials_exception
   return create_acesss_token(subject=user.username)


