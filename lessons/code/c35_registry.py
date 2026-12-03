# Only deploy a model that is in the registry, approved,
# owned and unchanged since approval.
import hashlib
artifact = b"...model weights bytes..."
REGISTRY = {
    "fraud-scorer:4.1": {
        "sha256": hashlib.sha256(artifact).hexdigest(),
        "status": "approved", "owner": "Risk Analytics",
        "model_card": True},
    "fraud-scorer:4.2": {
        "sha256": "0" * 64, "status": "in review",
        "owner": "Risk Analytics", "model_card": True},
}

def can_deploy(name, data):
    entry = REGISTRY.get(name)
    if entry is None:
        return "BLOCK: not in registry"
    if entry["status"] != "approved":
        return "BLOCK: status is " + entry["status"]
    if not (entry["owner"] and entry["model_card"]):
        return "BLOCK: missing owner or model card"
    if hashlib.sha256(data).hexdigest() != entry["sha256"]:
        return "BLOCK: file differs from approved version"
    return "ALLOW"

print("4.1:", can_deploy("fraud-scorer:4.1", artifact))
print("4.2:", can_deploy("fraud-scorer:4.2", artifact))
print("4.1 tampered:", can_deploy("fraud-scorer:4.1", b"x"))
print("shadow model:", can_deploy("my-test-model", artifact))
