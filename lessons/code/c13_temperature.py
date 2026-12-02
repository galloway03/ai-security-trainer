# Temperature reshapes the probabilities a model samples from.
import numpy as np

# model scores for three possible next words
logits = np.array([2.0, 1.0, 0.2])
words = ["approved", "pending", "denied"]

def softmax(z, t):
    e = np.exp(z / t - np.max(z / t))
    return e / e.sum()

for t in (0.2, 1.0, 2.0):
    p = softmax(logits, t)
    print(f"T={t}: " + ", ".join(f"{w} {x:.2f}" for w, x in zip(words, p)))
