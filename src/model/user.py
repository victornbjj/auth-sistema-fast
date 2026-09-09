from sqlalchemy import Column, Integer, String
from src.database.db import Base


class User(Base):
    __tablename__ = "tb_users"

    id= Column(Integer, primary_key=True, index=True)
    username= Column(Integer, nullable=False, unique=True)
    email= Column(String, unique=True, index=True)
    hashed_password= Column(String)

   


