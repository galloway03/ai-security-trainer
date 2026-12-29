# Keep each claim with its source and date; show conflicts.
claims = [
    {"fact": "market size", "value": "$4.1B", "src": "report-A",
     "date": "2025-06"},
    {"fact": "market size", "value": "$3.6B", "src": "report-B",
     "date": "2024-01"},
    {"fact": "growth", "value": "12%", "src": "report-A",
     "date": "2025-06"},
]
by_fact = {}
for c in claims:
    by_fact.setdefault(c["fact"], []).append(c)
for fact, cs in by_fact.items():
    if len({c["value"] for c in cs}) > 1:
        print(f"{fact}: sources disagree:")
        for c in cs:
            print(f"  {c['value']} ({c['src']}, {c['date']})")
    else:
        c = cs[0]
        print(f"{fact}: {c['value']} ({c['src']}, {c['date']})")
