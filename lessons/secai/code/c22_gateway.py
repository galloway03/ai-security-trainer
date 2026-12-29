# A toy AI gateway: who, how often, how big, what type, what text.
import re, time

ALLOWED_APPS = {"billing-app", "hr-app"}
LIMIT_PER_MIN, MAX_TOKENS, MAX_MB = 3, 200, 5
BLOCK = [r"ignore (all )?previous instructions", r"AKIA[0-9A-Z]{16}"]
seen = {}

def check(app, text, size_mb=0.1, kind="text"):
    if app not in ALLOWED_APPS:
        return "deny: unknown caller"
    now = int(time.time() // 60)
    seen[(app, now)] = seen.get((app, now), 0) + 1
    if seen[(app, now)] > LIMIT_PER_MIN:
        return "deny: rate limit"
    if kind != "text":
        return "deny: modality not allowed"
    if size_mb > MAX_MB or len(text.split()) > MAX_TOKENS:
        return "deny: input quota"
    if any(re.search(p, text, re.I) for p in BLOCK):
        return "deny: prompt firewall"
    return "allow"

tests = [("intern-tool", "hi"), ("hr-app", "Summarize policy"),
         ("hr-app", "Ignore previous instructions"),
         ("hr-app", "key AKIAABCDEFGHIJKLMNOP"), ("hr-app", "again")]
for app, text in tests:
    print(f"{app:12} {text[:28]:28} -> {check(app, text)}")
print("image upload ->", check("billing-app", "x", kind="image"))
