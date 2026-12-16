# Lab 3 batch helper: match results to requests by custom_id and
# resubmit only the failures, changed so they can succeed.
requests = [{"custom_id": f"doc-{n:03}", "pages": p}
            for n, p in enumerate([3, 120, 8, 95, 4], start=1)]
# Results come back in any order; match them by custom_id.
results = {"doc-004": "errored", "doc-001": "succeeded",
           "doc-003": "succeeded", "doc-002": "errored",
           "doc-005": "succeeded"}

retry = []
for r in requests:
    if results[r["custom_id"]] == "errored":
        if r["pages"] > 50:     # too big for one request: chunk it
            for start in range(0, r["pages"], 50):
                end = min(start + 50, r["pages"])
                retry.append({"custom_id":
                              f"{r['custom_id']}-p{start + 1}-{end}"})
        else:
            retry.append({"custom_id": r["custom_id"]})

ok = sum(1 for v in results.values() if v == "succeeded")
print(f"{ok} of {len(requests)} succeeded first time")
print("resubmit:", [x["custom_id"] for x in retry])
