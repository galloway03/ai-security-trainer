# Resume continues one history. Fork copies the history so you can try
# another approach. Files on disk are shared by every session.
import copy

disk = {"app.py": "v1"}
sessions = {"main": ["read app.py", "plan: add cache"]}

sessions["main"].append("edited app.py")            # resume: same list
disk["app.py"] = "v2 (cache)"

sessions["try-b"] = copy.deepcopy(sessions["main"])  # fork history
sessions["try-b"].append("plan B: add index instead")
disk["app.py"] = "v3 (index)"                        # real file change

for name, hist in sessions.items():
    print(f"{name}: {hist[-1]!r} ({len(hist)} turns)")
print("app.py on disk for BOTH sessions:", disk["app.py"])
