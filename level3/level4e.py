from fastapi import FastAPI, status, HTTPException,Depends
from pydantic import BaseModel
from datetime import datetime, timedelta
from jose import jwt, JWTError
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

app = FastAPI()

SECRET_KRY = "my_secret_key"
TOKEN_EXPIRY_IN_MINUTES = 30
ALOGORITHM = "HS256"

security = HTTPBearer()

class LoginRequest(BaseModel):
    username : str
    password : str

def create_access_token(data : dict):
    to_encode = data.copy()
    expiry = datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRY_IN_MINUTES)
    to_encode.update({"exp":expiry})
    return jwt.encode(to_encode,SECRET_KRY,algorithm=ALOGORITHM)

@app.post("/login")
def login(data:LoginRequest):
    if data.username == "admin" and data.password == "admin123":
        token = create_access_token({"sub":data.username})
        return ({"access_token":token,
                 "user": data.username,
                 "message": "successfull"})
    
    raise HTTPException(status_code=401,detail = "Invalid credentials")

def get_current_user(
    credentials:HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials

    try:

        payload = jwt.decode(token,SECRET_KRY,algorithms=[ALOGORITHM])
        return payload.get("sub")
    except JWTError:
        return HTTPException(status_code=401,detail = 'Invalid input')
    
    
    
       