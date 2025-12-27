from math import sqrt

def similarity(v1,v2):
    dot =sum(a*b for a, b in zip(v1,v2))
    mag1 = sqrt(sum(a*a for a in v1))
    mag2 = sqrt(sum(b*b for b in v2))
    return dot/(mag1*mag2)

# Fake embeddings (pretend these came from a model)

leave_policy = [1, 0.9, 0.8]
employee_leaves = [0.95,0.85,0.75]
cook_pasta = [0.1,0.2,0.3]

print("leaves vs employee:", similarity(leave_policy,employee_leaves))
print("leaves vs pasta :", similarity(leave_policy,cook_pasta))