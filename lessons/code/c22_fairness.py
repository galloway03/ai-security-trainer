# Outcomes of a screening model for two applicant groups.
# Each row: (group, qualified?, selected?)
rows = ([("A", 1, 1)] * 40 + [("A", 1, 0)] * 10
        + [("A", 0, 1)] * 10 + [("A", 0, 0)] * 40
        + [("B", 1, 1)] * 20 + [("B", 1, 0)] * 20
        + [("B", 0, 1)] * 5 + [("B", 0, 0)] * 55)

def rate(group, only_qualified=False):
    sel = [s for g, q, s in rows
           if g == group and (q or not only_qualified)]
    return sum(sel) / len(sel)

sel = {g: rate(g) for g in "AB"}
tpr = {g: rate(g, only_qualified=True) for g in "AB"}
for g in "AB":
    print(f"Group {g}: selection rate {sel[g]:.2f}, "
          f"true positive rate {tpr[g]:.2f}")
ratio = min(sel.values()) / max(sel.values())
print(f"Impact ratio (lower/higher selection): {ratio:.2f}")
print("Below four-fifths (0.80)?", ratio < 0.8)
print(f"Equal opportunity gap (TPR): {tpr['A'] - tpr['B']:.2f}")
