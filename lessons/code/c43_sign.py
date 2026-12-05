# The build signs the model artifact. Deployment verifies
# the signature with the public key before promoting it.
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.exceptions import InvalidSignature

build_key = ed25519.Ed25519PrivateKey.generate()  # in a KMS/HSM
public_key = build_key.public_key()               # given to deploy

model = b"model weights v7"
signature = build_key.sign(model)

def verify(artifact, sig):
    try:
        public_key.verify(sig, artifact)
        return "verified: promote"
    except InvalidSignature:
        return "REJECT: signature doesn't match"

print("original:", verify(model, signature))
print("swapped: ", verify(b"model weights v7 + backdoor", signature))
