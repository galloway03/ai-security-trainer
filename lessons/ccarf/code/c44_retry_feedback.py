# Validate, then retry with the exact error. Stop after a few tries.
def validate(out):
    errs = []
    if not out.get("date", "").count("-") == 2:
        errs.append("date must be YYYY-MM-DD")
    if out.get("amount", -1) < 0:
        errs.append("amount must be a positive number")
    return errs

replies = [{"date": "03/04/2026", "amount": -12.0},   # stand-in tries
           {"date": "2026-03-04", "amount": -12.0},
           {"date": "2026-03-04", "amount": 12.0}]
feedback = ""
for n, out in enumerate(replies, 1):
    errs = validate(out)
    print(f"try {n}: {out}")
    print("   ", "; ".join(errs) or "valid")
    if not errs:
        break
    feedback = "Fix these: " + "; ".join(errs)   # goes in next prompt
