# Vague rules flag everything. Explicit criteria cut false positives.
findings = [
    {"issue": "SQL built with f-string", "user_input": True},
    {"issue": "SQL built with f-string", "user_input": False},
    {"issue": "TODO comment", "user_input": False},
    {"issue": "long function", "user_input": False},
]
real = {0}                                  # only finding 0 matters

vague = [i for i, _ in enumerate(findings)]  # "flag anything risky"
explicit = [i for i, f in enumerate(findings)
            if "SQL" in f["issue"] and f["user_input"]]
for name, flagged in (("vague", vague), ("explicit", explicit)):
    fp = len([i for i in flagged if i not in real])
    print(f"{name:8} flagged {len(flagged)}, false positives {fp}")
