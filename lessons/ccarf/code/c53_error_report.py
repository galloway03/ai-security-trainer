# A failing subagent reports what failed, what it tried, what it has.
def subagent(source):
    if source == "patents":
        return {"status": "failed", "error": "timeout after 3 retries",
                "tried": ["search 2024", "search 2025"],
                "partial": ["2 filings found before timeout"]}
    return {"status": "ok", "findings": [f"{source}: 5 items"]}

results = {s: subagent(s) for s in ("news", "patents", "papers")}
for s, r in results.items():
    if r["status"] == "ok":
        print(f"{s}: {r['findings']}")
    else:
        print(f"{s}: FAILED ({r['error']})")
        print(f"  kept: {r['partial']}")
print("final report notes gap in patents instead of hiding it")
