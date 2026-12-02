# Differential privacy: add calibrated Laplace noise
# to a count before releasing it.
import numpy as np

rng = np.random.default_rng(42)
true_count = 128           # e.g. patients with a condition
sensitivity = 1            # one person changes a count by at most 1
for epsilon in (0.1, 1.0, 5.0):
    noisy = true_count + rng.laplace(0, sensitivity / epsilon)
    print(f"epsilon={epsilon}: released {noisy:.1f}")
# smaller epsilon -> more noise -> stronger privacy, less accuracy
