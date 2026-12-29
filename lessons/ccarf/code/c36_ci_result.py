# In CI: read Claude Code's JSON result and fail the job on problems.
import json

raw = ('{"type": "result", "subtype": "success", "num_turns": 7,'
       ' "total_cost_usd": 0.42, "result": "2 issues found"}')
MAX_TURNS, MAX_COST = 10, 1.00
r = json.loads(raw)

problems = []
if r["subtype"] != "success":
    problems.append("run did not finish: " + r["subtype"])
if r["num_turns"] > MAX_TURNS or r["total_cost_usd"] > MAX_COST:
    problems.append("over the turn or budget cap")
print("review:", r["result"])
print("exit 1:" if problems else "exit 0", "; ".join(problems))
