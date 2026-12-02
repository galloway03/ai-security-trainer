# Classify records before they enter a training set.
# Simple patterns catch obvious cases only; real
# pipelines add better detectors and human review.
import re
PATTERNS = {
    "email": re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"),
    "us_ssn": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "card": re.compile(r"\b(?:\d[ -]?){13,16}\b"),
}

def luhn_ok(digits):
    total = 0
    for i, d in enumerate(reversed(digits)):
        n = int(d) * (2 if i % 2 else 1)
        total += n - 9 if n > 9 else n
    return total % 10 == 0

def classify(text):
    found = set()
    for label, pat in PATTERNS.items():
        for m in pat.findall(text):
            digits = re.sub(r"\D", "", m)
            if label == "card" and not luhn_ok(digits):
                continue
            found.add(label)
    return sorted(found)

records = [
    "Router reboots fixed the outage on floor 3.",
    "Contact jane.doe@example.com about the refund.",
    "Card 4111 1111 1111 1111 was declined twice.",
    "Employee SSN 123-45-6789 on the form.",
]
for r in records:
    tags = classify(r)
    verdict = "HOLD for review" if tags else "OK to train"
    print(f"{verdict:<15} {tags} {r}")
