# AI telemetry: one session ID links prompt, retrieval and
# tool call; secrets are masked; each record carries the
# hash of the one before, so edits are detectable.
import hashlib, json, re

def mask(text):
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[EMAIL]", text)
    return re.sub(r"sk-[A-Za-z0-9]{8,}", "[API_KEY]", text)

log, prev = [], "0" * 64
def write(event):
    global prev
    rec = dict(event, prev=prev)
    rec["text"] = mask(rec.get("text", ""))
    prev = hashlib.sha256(json.dumps(rec, sort_keys=True)
                          .encode()).hexdigest()
    log.append(rec)

write({"session": "s-81", "type": "prompt",
       "text": "Email bo@example.com my key sk-ABCD1234EFGH"})
write({"session": "s-81", "type": "retrieval", "text": "doc-77"})
write({"session": "s-81", "type": "tool_call", "text": "send_email"})
for r in log:
    print(r["session"], r["type"], "|", r["text"])

def verify(records):
    p = "0" * 64
    for r in records:
        if r["prev"] != p:
            return "TAMPERED"
        p = hashlib.sha256(json.dumps(r, sort_keys=True)
                           .encode()).hexdigest()
    return "intact"

print("Chain:", verify(log))
log[1]["text"] = "doc-12"
print("After edit:", verify(log))
