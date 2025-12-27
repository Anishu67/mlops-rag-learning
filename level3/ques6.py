from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from datetime import datetime, timedelta
from jose import jwt, JWTError
from pydantic import BaseModel

#STARTING THE APPLICATION 
app = FastAPI()

#CONFIG SETUP

SECRET_KEY = 'your_secret_key'
ALGORITHM = "HS256"
TOKEN_EXPIRY_IN_MINUTES = 15

#ADDING SECURITY

security = HTTPBearer()

class LoginRequest(BaseModel):
    username : str
    password : str

def create_access_token(data:dict):
    to_encode = data.copy()
    expiry = datetime.utcnow() + timedelta(minutes = TOKEN_EXPIRY_IN_MINUTES)
    to_encode.update({"exp":expiry})
    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)

@app.post("/login")

def login(data:LoginRequest):
    if data.username == 'admin' and data.password == "admin123":
        token = create_access_token({"sub":data.username})
        return {
            "access_token": token,
            "username":data.username,
            "message":"You have logged in successfully"
        }
    raise HTTPException(
        status_code=401,
        detail = "Invalid credentials"

            )    
def get_current_user(
        credentials : HTTPAuthorizationCredentials = Depends(security)
          ):
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token bro"
            )

        return username

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token bro"
        )
    
@app.get("/protected")

def protected(user : str = Depends(get_current_user)):

    if not user :
        raise HTTPException(status_code=401,detail = 'Invalid input token')
    return {
        "message": f"{user} you are logged in bro"
    }
    
@app.get("/profile")
def profile(user : str = Depends(get_current_user)):
    return {
        "role":"Admin",
        "username":user
    }


              