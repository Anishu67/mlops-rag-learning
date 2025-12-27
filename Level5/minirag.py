import faiss
import numpy as np

# Knowledge Base
# -------------------------
documents = [
    "Company leave policy allows 20 paid leaves per year.",
    "Employees can take casual and sick leaves.",
    "Pasta is an Italian dish made from wheat.",
    "Italian food includes pizza and pasta."
]

# -------------------------
# Fake Embeddings
# -------------------------
embeddings = np.array([
    [1, 1, 1],
    [0.9, 1.1, 1.0],
    [-1, -1, -1],
    [-0.9, -1.0, -1.1]
]).astype("float32")

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("Total documents are :",index.ntotal)

question = "Company leave policy allows 20 paid leaves per year."

query_embedding = np.array([[1,1,1]]).astype("float32")

distances , indices = index.search(query_embedding, k =2)

retrieve_docs = []

for idx in indices[0]:
    retrieve_docs.append(documents[idx])


answer = " ".join(retrieve_docs)


print("question : ", question)

print("retrieved documents :" )
for doc in retrieve_docs:
    print("-",doc)

print("answer : ", answer)

