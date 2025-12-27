from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer , HTTPAuthorizationCredentials
from pydantic import BaseModel
from jose import jwt, JWTError
from datetime import datetime, timedelta

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
import requests

app = FastAPI()
security = HTTPBearer()

SECRET_KEY = "my_secret_key"
TOKEN_EXPIRE_IN_MINUTES = 30
ALGORITHM = "HS256"

class LoginRequest(BaseModel):
    username : str
    password:str

class ChatRequest(BaseModel):
    question:str

def create_access_token(data:dict):
    payload = data.copy()
    payload["exp"] = datetime.utcnow() + timedelta(minutes=TOKEN_EXPIRE_IN_MINUTES)
    return jwt.encode(payload, SECRET_KEY,algorithm=ALGORITHM)


def get_current_user(credentials : HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials

    try:
        payload = jwt.decode(token, SECRET_KEY,algorithms=[ALGORITHM])
        return payload.get("sub")
    except JWTError:
        raise HTTPException(
            status_code= 401,
            detail = "Invalid token"
        )
    
@app.post("/login")
def login(data : LoginRequest):
    if data.username == "admin" and data.password == "admin123":
        token = create_access_token({"sub":data.username})
        return {
            "access_token" : token,
            "message" : "You have logged in successfully"
        }
    
    raise HTTPException(
        status_code = 401,
        detail = "Invalid Credentials"
    )


embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

from pdf_loader import load_pdf_text
from chunker import chunk_text

raw_text = load_pdf_text("sample_policy.pdf")
documents = chunk_text(raw_text)

doc_embeddings = embedding_model.encode(documents)
doc_embeddings = np.array(doc_embeddings).astype("float32")

index = faiss.IndexFlatL2(doc_embeddings.shape[1])
index.add(doc_embeddings)

def ask_rag(question:str) ->str:
    query_embedding = embedding_model.encode([question])
    query_embedding = np.array(query_embedding).astype("float32")

    _, indices =  index.search(query_embedding, k = 2)
    retrived_doc = [documents[i] for i in indices[0]]

    context = "\n".join(retrived_doc)

    prompt= f"""
You are a strict question answering system.

Rules:
- Use ONLY the information present in the context.
- Do NOT add extra explanations.
- Do NOT invent policies, companies, or laws.
- If the answer is present, respond in ONE short sentence.
- If the answer is NOT present, respond exactly with: I don't know.

context :
{context}

question :
{question}

"""
    response = requests.post(
        "http://host.docker.internal:11434/api/generate",
        json = {
            "model":"phi3:mini",
            "prompt":prompt,
            "stream" : False
        }
    )   

    data = response.json()
    if "response" in data:
        return data["response"]
    else:
        raise HTTPException(status_code=500, detail=data)

@app.post("/chat")

def chat(
    data:ChatRequest,
    user : str = Depends(get_current_user)
):

    answer = ask_rag(data.question)

    return{
        "user": user,
        "question": data.question,
        "answer": answer

    }

