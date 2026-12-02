# An illustrative risk register. Scales and thresholds
# are examples an organization would set for itself.
risks = [
    {"use": "Internal search over policy documents",
     "likelihood": 3, "impact": 2, "autonomy": "suggests"},
    {"use": "Agent that issues customer refunds",
     "likelihood": 3, "impact": 4, "autonomy": "acts"},
    {"use": "Model that recommends loan decisions",
     "likelihood": 3, "impact": 5, "autonomy": "suggests"},
]
BUMP = {"suggests": 0, "acts": 1}   # acting raises the tier

def tier(r):
    score = r["likelihood"] * r["impact"]
    level = 0 if score < 8 else 1 if score < 12 else 2
    level = min(2, level + BUMP[r["autonomy"]])
    return score, ["Low", "Medium", "High"][level]

for r in risks:
    score, t = tier(r)
    print(f"{t:<6} score {score:>2}  {r['use']}")

TRIGGERS = {"model update", "drift alert", "new data source",
            "new use", "incident", "new vulnerability"}
event = "new data source"
print("Reassess now?", event in TRIGGERS)
