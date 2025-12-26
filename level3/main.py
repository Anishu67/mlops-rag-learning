from fastapi import FastAPI
from pydantic import BaseModel
from fastapi import HTTPException

app = FastAPI()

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

class login_check(BaseModel):
    token:str

@app.post("/login")

def check_access(data:login_check):
    if  data.token =="valid":
        return {"message":"Login Successfully"}
    raise HTTPException(status_code=401,detail="acess denied")
    