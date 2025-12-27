import faiss
import numpy as np
import requests
from sentence_transformers import SentenceTransformer


embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "Company leave policy allows 20 paid leaves per year.",
    "Employees can take casual and sick leaves.",
    "Pasta is an Italian dish made from wheat.",
    "Italian food includes pizza and pasta."
]

doc_embeddings = embedding_model.encode(documents)
doc_embeddings = np.array(doc_embeddings).astype("float32")

#Build faiss index

dimension = doc_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

index.add(doc_embeddings)

# 5. RAG function

def ask_rag(question:str) -> str:
    query_embedding = embedding_model.encode([question])
    query_embedding = np.array(query_embedding).astype("float32")

    # Retrieve top 2 documents
    _, indices = index.search(query_embedding, k=2)
    retrieved_docs = [documents[i] for i in indices[0]]

    context = "\n".join(retrieved_docs)

    prompt = f"""
You are a helpful assistant.
Answer the question ONLY using the context below.
If the answer is not present, say "I don't know".

context : 
{context}

Question:
{question}

"""

    response = requests.post(
         "http://localhost:11434/api/generate",
         json = {
             "model" : "llama3.1",
             "prompt" : prompt,
             "stream" : False
         }

    ) 

    return response.json()["response"]


question = "How many leaves do employees get?"
print("Question:", question)
print("Answer:", ask_rag(question))