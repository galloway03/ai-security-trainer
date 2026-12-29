# Selection rates and the four-fifths rule of thumb.
applicants = {"group A": (300, 180), "group B": (250, 90)}
rates = {g: picked / total for g, (total, picked) in applicants.items()}
best = max(rates.values())
for g, r in rates.items():
    ratio = r / best
    note = "below 0.8: possible adverse impact" if ratio < 0.8 else "ok"
    print(f"{g}: rate {r:.0%}, ratio {ratio:.2f} -> {note}")
