import faiss
import numpy as np

documents = ([
    "Today is holiday",
    "I love cricket",
    "When is the next holiday",
    "Shubham plays good cricket"    
])

embeddings = np.array([
    [1,1,1],
    [-1,-1,-1],
    [1.1,1.0,0.95],
    [-1.1,-1.0,-0.95]
]).astype("float32")

dimension = embeddings.shape[1]

index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

print("total vectors saved : ", index.ntotal)

query = np.array([[-1,-1,-1]]).astype("float32")

distances, indices = index.search(query , k=2)

print("Indices :", indices)
print("distances :", distances)

print("Releavant documents are ")
for idx in indices[0]:
    print("-", documents[idx])