# Pseudonymization with a keyed hash: consistent codes,
# but anyone holding the key can re-identify people.
import hmac, hashlib

# placeholder only: load the real key from a secrets manager
SECRET_KEY = b"demo-key"

def pseudonym(value: str) -> str:
    digest = hmac.new(SECRET_KEY, value.encode(), hashlib.sha256)
    return "CUST_" + digest.hexdigest()[:10]

print(pseudonym("maria.lopez@example.com"))
print(pseudonym("maria.lopez@example.com"))   # same input, same code
print(pseudonym("sam.chen@example.com"))
