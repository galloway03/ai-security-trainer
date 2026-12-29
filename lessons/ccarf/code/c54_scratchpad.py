# Save findings to a scratchpad so later turns don't depend on memory.
import json, os, tempfile

pad = os.path.join(tempfile.mkdtemp(), "findings.json")
def note(key, value):
    data = json.load(open(pad)) if os.path.exists(pad) else {}
    data[key] = value
    json.dump(data, open(pad, "w"))

note("auth entry point", "src/auth/login.py:42")
note("session store", "redis, key prefix sess:")
note("open question", "who calls refresh_token()?")
for k, v in json.load(open(pad)).items():
    print(f"{k}: {v}")
