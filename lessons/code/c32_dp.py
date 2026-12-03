# Release a count with differential privacy (Laplace noise).
# Noise scale = sensitivity / epsilon. One person changes a
# count by at most 1, so sensitivity is 1.
import random
random.seed(7)
true_count = 412   # e.g. patients with a condition

def laplace(scale):
    # Difference of two exponentials is Laplace-distributed.
    return random.expovariate(1 / scale) - \
        random.expovariate(1 / scale)

for eps in [0.1, 1.0, 10.0]:
    scale = 1 / eps
    draws = [true_count + laplace(scale) for _ in range(5)]
    shown = ", ".join(f"{d:.0f}" for d in draws)
    print(f"epsilon {eps:>4}: noise scale {scale:>4}  -> {shown}")
print("Smaller epsilon: more noise, stronger privacy.")
