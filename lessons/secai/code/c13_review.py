# Decide which AI decisions a person must review first.
decisions = [  # (id, action, model confidence, impact)
    (1, "close alert", 0.97, "low"),
    (2, "lock account", 0.95, "high"),
    (3, "close alert", 0.61, "low"),
    (4, "block vendor IP", 0.88, "high"),
]

def route(confidence, impact):
    if impact == "high":
        return "human approves first (in the loop)"
    if confidence < 0.80:
        return "human reviews (low confidence)"
    return "automatic, sampled for audit"

for n, action, conf, impact in decisions:
    print(n, action, "->", route(conf, impact))
