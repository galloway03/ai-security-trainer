# Preserve evidence before containment changes anything.
import hashlib, json
from datetime import datetime, timezone

artifacts = {"model.bin": b"weights-suspect",
             "system_prompt.txt": b"You are ...",
             "guardrail.json": b'{"pii_filter": false}'}
evidence = {}

def preserve():
    stamp = datetime(2026, 12, 3, 14, 5, tzinfo=timezone.utc)
    for name, data in artifacts.items():
        evidence[name] = {"sha256": hashlib.sha256(data).hexdigest(),
                          "copy": data, "taken": stamp.isoformat()}
    return len(evidence)

def rollback():
    if set(evidence) != set(artifacts):
        return "refused: preserve evidence first"
    artifacts["model.bin"] = b"weights-known-good"
    return "rolled back to known-good model"

print(rollback())
print("preserved", preserve(), "artifacts")
print(rollback())
copy = evidence["model.bin"]
ok = hashlib.sha256(copy["copy"]).hexdigest() == copy["sha256"]
print("evidence copy verifies:", ok, "| taken", copy["taken"])
