from fastapi import FastAPI 
from src.database.db import Base, engine
from src.controller.auth import router  


Base.metadata.create_all(bind=engine)

app = FastAPI()


app.include_router(router)