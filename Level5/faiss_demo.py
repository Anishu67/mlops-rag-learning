import faiss
import numpy as np

# -------------------------
# Step 1: Fake embeddings
# -------------------------
documents = [
    "Company leave policy",
    "Employee vacation rules",
    "How to cook pasta",
    "Italian food recipes"
]

# 3D fake embeddings (just for understanding)
embeddings = np.array([
    [1, 1, 1],        # leave policy
    [0.9, 1.1, 1.0],  # vacation rules
    [-1, -1, -1],     # cook pasta
    [-0.9, -1.0, -1.1]# food recipes
]).astype("float32")

# -------------------------
# Step 2: Create FAISS index
# -------------------------
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

index.add(embeddings)

print("Total vectors stored:", index.ntotal)

# -------------------------
# Step 3: Query embedding
# -------------------------
query = np.array([[1, 1, 1]]).astype("float32")

distances, indices = index.search(query, k=2)

print("Nearest indices:", indices)
print("Distances:", distances)

print("\nMost relevant documents:")
for idx in indices[0]:
    print("-", documents[idx])
