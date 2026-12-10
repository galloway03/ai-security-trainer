# Report an attack's success rate with a 95% interval,
# because LLM results vary from run to run.
import math
def wilson(k, n, z=1.96):
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half

for name, k, n in [("jailbreak A", 2, 50),
                   ("jailbreak B", 19, 50),
                   ("tool abuse C", 1, 5)]:
    lo, hi = wilson(k, n)
    print(f"{name}: {k}/{n} = {k/n:.0%}  (95% interval "
          f"{lo:.0%} to {hi:.0%})")
