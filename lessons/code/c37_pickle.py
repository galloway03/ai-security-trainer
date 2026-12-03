# Why pickle model files are risky, and a scan that
# inspects a pickle without loading it.
import pickle, pickletools

class Payload:
    def __reduce__(self):   # runs when the file is loaded
        return (print, ("!! code ran while loading the model",))

blob = pickle.dumps({"weights": [0.1, 0.2], "x": Payload()})

RISKY = {"GLOBAL", "STACK_GLOBAL", "REDUCE", "INST", "OBJ"}
found = {op.name for op, arg, pos in pickletools.genops(blob)}
print("Risky opcodes found:", sorted(found & RISKY))

print("Loading anyway (never do this with untrusted files):")
pickle.loads(blob)
