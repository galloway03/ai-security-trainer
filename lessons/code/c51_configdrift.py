# Treat prompts, model versions and guardrail settings as
# configuration items: baseline them, then check for drift.
import hashlib, json

def h(value):
    return hashlib.sha256(json.dumps(value).encode()).hexdigest()[:12]

approved = {
    "system_prompt": "You are a support assistant. Never ...",
    "model_version": "support-model-2026-10-01",
    "guardrail": {"toxicity_block": 0.7, "pii_filter": True},
}
baseline = {k: h(v) for k, v in approved.items()}

running = dict(approved)
running["guardrail"] = {"toxicity_block": 0.95, "pii_filter": False}

for item, value in running.items():
    status = "ok" if h(value) == baseline[item] else "DRIFT"
    print(f"{item:<14} {status}")
