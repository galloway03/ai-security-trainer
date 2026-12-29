# Hub and spoke: the coordinator splits the work, each subagent
# returns findings tagged with its source, and the coordinator merges.
def subagent(topic):                      # stand-in for a subagent
    found = {"solar": [("cost fell 10%", "iea-2025")],
             "wind": [("capacity up 8%", "gwec-2025")],
             "storage": []}
    return {"topic": topic, "findings": found[topic]}

plan = ["solar", "wind", "storage"]       # coordinator decomposes
results = [subagent(t) for t in plan]     # could run in parallel

report, gaps = [], []
for r in results:
    if not r["findings"]:
        gaps.append(r["topic"])
    for claim, src in r["findings"]:
        report.append(f"{r['topic']}: {claim} [{src}]")
print("\n".join(report))
print("coverage gaps to send back out:", gaps)
