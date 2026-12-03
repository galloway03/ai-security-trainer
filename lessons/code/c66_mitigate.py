# Rank mitigations by risk reduced per unit of effort, then
# estimate what's left. Numbers are illustrative judgments.
risk = 0.40   # chance an injection causes a harmful action
options = [
    {"name": "least-privilege tools", "reduces": 0.70, "effort": 2},
    {"name": "human approval on payments", "reduces": 0.80,
     "effort": 3},
    {"name": "input filter", "reduces": 0.30, "effort": 1},
    {"name": "retrain model", "reduces": 0.20, "effort": 8},
]
ranked = sorted(options, key=lambda o: -o["reduces"] / o["effort"])
for o in ranked:
    print(f"{o['reduces'] / o['effort']:.2f}  {o['name']}")

residual = risk
for o in ranked[:3]:
    residual *= (1 - o["reduces"])
print(f"Risk {risk:.0%} -> about {residual:.1%} with the top three")
print("Residual risk remains: monitor it and assign an owner.")
