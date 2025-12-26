# from fastapi import FastAPI
# from pydantic import BaseModel
# from fastapi import HTTPException

# app = FastAPI()

# @app.get("/")
# def home():
#     return  {"message":"Backend is running"}

# @app.get("/greet")
# def greet(name:str):
#     return {"message": f"Welcome to the world of python {name}"}


# class LoginRequest(BaseModel):
#     username: str
#     password: str

# @app.post("/login")
# def login(data: LoginRequest):
#     if data.username == "admin" and data.password == "admin123":
#         return {"message": "Login successful"}
#     return {"message": "Invalid credentials"}

# @app.get("/sum")
# def sum(a,b):
#     return {"message":f"Sum of two numbers is {a+b}"} 

# @app.get("/health")

# def health():
#     return {"response":"ok"}

# @app.get("/square")
# def square(number):
#     return {"message": f"square of a number is {number}"}

# @app.get("/square/{number}")
# def square(number: float):
#     result = number ** 2
#     return {
#         "input":number,
#         "square":result
#     }

# class login_check(BaseModel):
#     token:str

# @app.post("/login")

# def check_access(data:login_check):
#     if  data.token =="valid":
#         return {"message":"Login Successfully"}
#     raise HTTPException(status_code=401,detail="acess denied")

#####################################LEVEL4##########################################

from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from jose import jwt, JWTError
from datetime import datetime, timedelta

app = FastAPI()

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

security = HTTPBearer()

class LoginRequest(BaseModel):
    username: str
    password: str

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

@app.post("/login")
def login(data: LoginRequest):
    if data.username == "admin" and data.password == "admin123":
        token = create_access_token({"sub": data.username})
        return {"access_token": token}
    raise HTTPException(status_code=401, detail="Invalid credentials")

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security)
):
    token = credentials.credentials
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.get("/protected")
def protected_route(user: str = Depends(get_current_user)):
    return {"message": f"Hello {user}, you are authenticated"}
