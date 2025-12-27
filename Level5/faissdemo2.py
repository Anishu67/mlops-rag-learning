import faiss
import numpy as np

documents = [
    "Company leave policy",
    "How to cook pasta",
    "Employee vacation rules",
    "Italian food recipes"
]

embeddings = np.array([
    [1,1,1],
    [-1,-1.0,-0.9],
    [0.95,1.0,1.2],
    [-1,-1,-1]
]).astype("float32")

dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("Total vector stored :", index.ntotal)

query = np.array([[1,1,1]]).astype("float32")

distances, indices = index.search(query , k=2)

print("relevant indices :", indices)
print("relevant distance : ", distances)

print("\nMost relevant documents:")
for idx in indices[0]:
    print("-", documents[idx])

