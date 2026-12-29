# Lab 3 starter: an AI-assisted triage step with guardrails on actions.
alerts = [
    {"id": 1, "type": "impossible travel", "user": "kim", "score": 0.93,
     "asset": "laptop"},
    {"id": 2, "type": "impossible travel", "user": "kim", "score": 0.91,
     "asset": "laptop"},
    {"id": 3, "type": "mass download", "user": "raj", "score": 0.58,
     "asset": "finance-db"},
    {"id": 4, "type": "malware hash", "user": "lee", "score": 0.99,
     "asset": "domain-controller"},
]
CRITICAL = {"domain-controller", "finance-db"}

def triage(alert):
    if alert["asset"] in CRITICAL:
        return "ticket + human approval before any action"
    if alert["score"] >= 0.90:
        return "auto-contain (reversible), log, notify analyst"
    return "ticket for analyst review"

seen = set()
for a in alerts:
    key = (a["type"], a["user"])
    if key in seen:
        print(f"alert {a['id']}: duplicate of an open ticket, linked")
        continue
    seen.add(key)
    print(f"alert {a['id']}: {a['type']:17} -> {triage(a)}")
