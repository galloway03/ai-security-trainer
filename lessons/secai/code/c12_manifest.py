# Record a hash for each training file, then catch a changed file.
import hashlib

def sha(data):
    return hashlib.sha256(data).hexdigest()[:16]

files = {"phish.csv": b"subject,label\nReset now,1\nLunch?,0\n",
         "benign.csv": b"subject,label\nAgenda,0\n"}
manifest = {name: sha(body) for name, body in files.items()}
for name, digest in manifest.items():
    print("recorded", name, digest)

# Later, someone flips a label in one file.
files["phish.csv"] = b"subject,label\nReset now,0\nLunch?,0\n"
for name, body in files.items():
    ok = sha(body) == manifest[name]
    print(f"{name}: {'OK' if ok else 'CHANGED - do not train'}")
