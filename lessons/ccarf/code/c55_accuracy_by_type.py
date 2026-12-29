# High overall accuracy can hide a weak document type.
from collections import defaultdict
sample = ([("invoice", True)] * 180 + [("invoice", False)] * 4 +
          [("receipt", True)] * 10 + [("receipt", False)] * 6)

by = defaultdict(lambda: [0, 0])
for kind, ok in sample:
    by[kind][0] += ok; by[kind][1] += 1
total = sum(ok for _, ok in sample) / len(sample)
print(f"overall: {total:.0%}")
for kind, (ok, n) in by.items():
    route = "auto" if ok / n >= 0.95 else "human review"
    print(f"{kind:8} {ok / n:.0%} of {n} -> {route}")
