# A STRIDE pass over the components of a RAG agent.
# Empty cells show where nobody has looked yet.
STRIDE = ["Spoofing", "Tampering", "Repudiation",
          "Info disclosure", "Denial of service", "Elevation"]
model = {
    "chat UI": {"Spoofing": "stolen session token",
                "Denial of service": "prompt flooding"},
    "retriever": {"Tampering": "poisoned documents",
                  "Info disclosure": "returns docs user can't see"},
    "LLM": {"Tampering": "indirect prompt injection",
            "Info disclosure": "system prompt leakage"},
    "email tool": {"Elevation": "agent sends as any user",
                   "Repudiation": "no record of who asked"},
    "vector DB": {},
}
for comp, threats in model.items():
    missing = [c for c in STRIDE if c not in threats]
    print(f"{comp:<11} {len(threats)} threats noted; "
          f"not yet considered: {len(missing)}")
print("vector DB has none: review it before sign-off.")
