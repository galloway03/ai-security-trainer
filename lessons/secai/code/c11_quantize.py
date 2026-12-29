# Shrink a tiny "model" two ways: int8 quantization and pruning.
weights = [0.82, -0.03, 0.41, -0.77, 0.01, 0.56, -0.02, -0.29]

# Quantization: map floats to integers -127..127 with one scale.
scale = max(abs(w) for w in weights) / 127
q = [round(w / scale) for w in weights]
back = [v * scale for v in q]
err = max(abs(a - b) for a, b in zip(weights, back))
print("int8 values:", q)
print(f"bytes: float32={4 * len(weights)} int8={len(weights)}")
print(f"largest rounding error: {err:.4f}")

# Pruning: zero out the half of the weights closest to zero.
cut = sorted(abs(w) for w in weights)[len(weights) // 2]
pruned = [w if abs(w) >= cut else 0.0 for w in weights]
print("pruned:", pruned)
print("nonzero kept:", sum(1 for w in pruned if w), "of", len(pruned))
