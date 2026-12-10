# Cryptographic erase: data encrypted under a key becomes
# unreadable once every copy of that key is destroyed.
from cryptography.fernet import Fernet, InvalidToken

key = Fernet.generate_key()
stored = Fernet(key).encrypt(b"customer embeddings v2")
print("Encrypted at rest:", stored[:24], "...")
print("Read with key:", Fernet(key).decrypt(stored))

key = None   # In practice: zeroize the key in the KMS or HSM.

try:
    Fernet(Fernet.generate_key()).decrypt(stored)
except InvalidToken:
    print("Without the original key, the data can't be read.")
