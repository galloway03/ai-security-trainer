# Record SHA-256 hashes of training files, then verify
# them before every training run.
import hashlib
def sha256(data):
    return hashlib.sha256(data).hexdigest()

files = {
    "train/part-0.csv": b"text,label\nrefund please,billing\n",
    "train/part-1.csv": b"text,label\nreset my login,access\n",
}
manifest = {name: sha256(d) for name, d in files.items()}

# Later, someone flips a label in part-1.
files["train/part-1.csv"] = b"text,label\nreset my login,billing\n"

for name, data in files.items():
    ok = sha256(data) == manifest[name]
    print(f"{name}: {'OK' if ok else 'CHANGED - stop training'}")
