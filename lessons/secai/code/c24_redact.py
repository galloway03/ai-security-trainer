# Redact, mask and pseudonymize the same record.
import hmac, hashlib, re

record = "Jane Roe, SSN 123-45-6789, card 4111 1111 1111 4417"
redacted = re.sub(r"\b\d{3}-\d{2}-\d{4}\b", "[REDACTED]", record)
masked = re.sub(r"(?:\d{4} ){3}(\d{4})", r"**** **** **** \1",
                redacted)
print("redact+mask:", masked)

# Pseudonym: same input -> same code, reversible only with a key
# and lookup table kept elsewhere. Still personal data under GDPR.
KEY = b"kept-in-a-key-vault"
def pseudo(name):
    tag = hmac.new(KEY, name.encode(), hashlib.sha256).hexdigest()
    return "PERSON-" + tag[:8]

print("pseudonym:  ", masked.replace("Jane Roe", pseudo("Jane Roe")))
print("same again: ", pseudo("Jane Roe"))
