from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from datetime import datetime, timedelta
from jose import jwt, JWTError

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import requests

from pdf_loader import load_pdf_text
from chunker import chunk_text

#declare security

app = FastAPI()
security = HTTPBearer()

SECRET_KEY = "your_secret_key"
EXPIRE_IN_MINUTES = 30
ALGORITHM = "HS256"

class LoginRequest(BaseModel):
    username : str
    password : str

def create_acess_token(data : dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(minutes = EXPIRE_IN_MINUTES)
    return jwt.encode(payload,SECRET_KEY,algorithm=ALGORITHM)


@app.post("/login")
def login(data : LoginRequest):
    if data.username == "admin" and data.password == "admin123":
        token = create_acess_token({"sub": data.username})
        return {
            "access_token" : token,
            "Message" : "Logged in successfully"
        }
    raise HTTPException(
        status_code=401,
        message = "Invalid Credentials"
    )  


def get_current_user(credentials : HTTPAuthorizationCredentials = Depends(security)):

    token = credentials.credentials
    try:

        payload = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError :
        raise HTTPException(
            status_code=401,
            detail = "Unauthorized user"
        )
    
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

raw_text = load_pdf_text("sample_policy.pdf")
chunks = chunk_text(raw_text)

embedding = embedding_model.encode(chunks)

dimension = embedding.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embedding).astype("float32"))

@app.post("/chat")
def chat(
    question : str,
    user : str = Depends(get_current_user)

):
    
    query_embedding = embedding_model.encode([question])
    distances, indices = index.search(np.array(query_embedding).astype("float32"),k =1 )
    context = chunks[indices[0][0]]

    prompt = f"""

You are a strict question answering system.

Rules:
- Use ONLY the information present in the context.
- Do NOT add extra explanations.
- Do NOT invent policies, companies, or laws.
- If the answer is present, respond in ONE short sentence.
- If the answer is NOT present, respond exactly with: I don't know.

context :
{context}

Question :
{question}

"""
    
    response = requests.post(
        "http://localhost:11434/api/generate",
        json = {
            "model":"tinyllama",
            "prompt":prompt,
            "stram":False
        }
    )

    data = response.json()

    # ✅ SAFE ACCESS
    answer = data.get("response")
    if not answer:
        raise HTTPException(
            status_code=500,
            detail=f"Ollama returned unexpected response: {data}"
        )

    return {
        "user": user,
        "answer": answer
    }

    
  