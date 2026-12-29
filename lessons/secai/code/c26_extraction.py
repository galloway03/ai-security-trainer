# Spot a query pattern that looks like model extraction.
from collections import Counter

log = [("u1", "amount=120"), ("u1", "amount=5000"), ("u2", "amount=40")]
log += [("u9", f"amount={a}") for a in range(100, 2100, 10)]

per_user = Counter(user for user, _ in log)
for user, n in per_user.items():
    vals = sorted(int(q.split("=")[1]) for u, q in log if u == user)
    steps = {b - a for a, b in zip(vals, vals[1:])}
    sweep = n > 50 and len(steps) == 1
    note = "systematic sweep: possible extraction" if sweep else "normal"
    print(f"{user}: {n} queries -> {note}")
