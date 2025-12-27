### This is a code of 

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

documents = [
    "Company leave policy allows 20 paid leaves per year.",
    "Employees can take casual and sick leaves.",
    "Pasta is an Italian dish made from wheat.",
    "Italian food includes pizza and pasta."
]


doc_embedded = model.encode(documents)

doc_embedded = np.array(doc_embedded).astype("float32")

#create faiss

dimension = doc_embedded.shape[1]
index = faiss.IndexFlatL2(dimension)

index.add(doc_embedded)

question = "How many leaves do employees get?"

query_embedding = model.encode([question])
query_embedding = np.array(doc_embedded).astype("float32")

#retribvel

distances , indices = index.search(query_embedding, k =2)

retrieved_doc = []
for idx in indices[0]:
    retrieved_doc.append(documents[idx])

answer = " ".join(retrieved_doc)

print("question :", question)

print("retrieve queries : ")
for doc in retrieved_doc:
    print("-", doc)

print("final answer :", answer)