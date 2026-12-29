# Iterate against concrete tests instead of vague feedback.
tests = [("$1,200.50", 1200.5), ("€3", 3.0), ("12", 12.0)]

attempts = [  # stand-ins for successive versions Claude writes
    lambda s: float(s.replace("$", "")),
    lambda s: float(s.replace("$", "").replace(",", "")),
    lambda s: float("".join(c for c in s if c.isdigit() or c == ".")),
]
for n, parse in enumerate(attempts, 1):
    fails = []
    for text, want in tests:
        try:
            ok = parse(text) == want
        except ValueError:
            ok = False
        if not ok:
            fails.append(text)
    print(f"attempt {n}: failing {fails or 'none'}")
    if not fails:
        break
