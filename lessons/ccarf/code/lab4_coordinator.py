# Lab 4 starter: subagents return structured results, including
# structured errors, and the coordinator keeps going with what it
# has, marking gaps and conflicts instead of hiding them.
def web_search(topic):
    if topic == "film":
        return {"status": "error", "failure": "timeout",
                "attempted": "AI in film production 2026",
                "partial": [], "alternatives": ["try news archive"]}
    return {"status": "ok", "findings": [
        {"claim": f"AI tools are widely used in {topic}",
         "source": f"https://example.org/{topic}",
         "published": "2026-05"}]}

def doc_analysis(topic):
    if topic == "music":
        return {"status": "ok", "findings": [
            {"claim": "34% of studios use AI mastering",
             "source": "Survey A", "published": "2026-03"},
            {"claim": "51% of studios use AI mastering",
             "source": "Survey B", "published": "2025-01"}]}
    return {"status": "ok", "findings": []}  # valid empty result

report, gaps = [], []
for topic in ["music", "writing", "film"]:    # broad decomposition
    for agent in (web_search, doc_analysis):
        r = agent(topic)
        if r["status"] == "error":
            gaps.append(f"{topic}: {r['failure']} on "
                        f"'{r['attempted']}'")
            continue
        report += [dict(f, topic=topic) for f in r["findings"]]

for f in report:
    print(f"[{f['topic']}] {f['claim']} ({f['source']}, "
          f"{f['published']})")
print("Coverage gaps:", gaps)
print("Note: the two music figures differ and have different dates;"
      " report both with sources rather than picking one.")
