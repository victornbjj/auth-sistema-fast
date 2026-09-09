import os
from dotenv import load_dotenv
from datetime import datetime, timedelta
import jwt


load_dotenv()



SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')



def create_acesss_token(subject: str, expires_minutes: int = 30):
    expire = datetime.utcnow() + timedelta(minutes=expires_minutes)
    payload = {"sub": subject, "exp" : expire}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


