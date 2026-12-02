# Embeddings turn text into vectors; similar meaning -> similar direction.
import numpy as np

def cosine(a, b):
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

# Toy 3-dimensional "embeddings".
# Real ones have hundreds or thousands of dimensions.
vec = {
    "reset my password":      np.array([0.9, 0.1, 0.0]),
    "I forgot my login":      np.array([0.8, 0.2, 0.1]),
    "quarterly sales report": np.array([0.0, 0.2, 0.9]),
}
q = vec["reset my password"]
for text, v in vec.items():
    print(f"{cosine(q, v):.2f}  {text}")
