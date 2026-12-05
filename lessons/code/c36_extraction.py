# Flag API keys whose query pattern looks like model
# extraction: very high volume of mostly unique inputs.
import random
random.seed(3)
logs = []
for _ in range(300):       # normal app: repeats common asks
    logs.append(("key-app", random.choice(["a", "b", "c"])))
for i in range(5000):      # scraper: systematic, all unique
    logs.append(("key-x91", f"probe-{i}"))
for _ in range(40):
    logs.append(("key-dev", random.choice(["t1", "t2"])))

stats = {}
for key, query in logs:
    s = stats.setdefault(key, {"n": 0, "uniq": set()})
    s["n"] += 1
    s["uniq"].add(query)

for key, s in stats.items():
    diversity = len(s["uniq"]) / s["n"]
    flag = s["n"] > 1000 and diversity > 0.9
    print(f"{key}: {s['n']:>5} queries, "
          f"{diversity:.0%} unique  {'<- review' if flag else ''}")
