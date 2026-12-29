# Check an AI inventory for missing governance details.
inventory = [
    {"name": "Support chatbot", "owner": "CX lead", "risk": "medium",
     "approved": True},
    {"name": "Resume screener", "owner": "", "risk": "high",
     "approved": False},
    {"name": "Log summarizer", "owner": "SOC manager", "risk": "",
     "approved": True},
]
for item in inventory:
    gaps = [field for field in ("owner", "risk") if not item[field]]
    if not item["approved"]:
        gaps.append("approval")
    status = "OK" if not gaps else "missing " + ", ".join(gaps)
    print(f"{item['name']:16} -> {status}")
