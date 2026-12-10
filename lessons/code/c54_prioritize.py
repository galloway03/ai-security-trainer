# Rank AI vulnerabilities by context, not severity alone.
vulns = [
    {"id": "Inference server RCE", "cvss": 9.1,
     "exposed": "internet", "impact": 5},
    {"id": "Notebook library flaw", "cvss": 9.8,
     "exposed": "isolated lab", "impact": 2},
    {"id": "Chatbot jailbreak", "cvss": None,
     "exposed": "internet", "impact": 3},
    {"id": "Old model, no patch", "cvss": None,
     "exposed": "internal", "impact": 4},
]
EXPOSURE = {"internet": 3, "internal": 2, "isolated lab": 1}

for v in vulns:
    v["priority"] = EXPOSURE[v["exposed"]] * v["impact"]
for v in sorted(vulns, key=lambda v: -v["priority"]):
    cvss = v["cvss"] if v["cvss"] is not None else "n/a"
    print(f"{v['priority']:>2}  {v['id']:<22} CVSS {cvss}")
print("No patch available? Add compensating controls and limits.")
