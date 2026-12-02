# A SOC assistant may suggest containment,
# but high-impact actions wait for a person.
HIGH_IMPACT = {"disable_account", "isolate_host", "block_domain"}

def handle(suggestion, analyst_approved=False):
    action, target = suggestion["action"], suggestion["target"]
    if action in HIGH_IMPACT and not analyst_approved:
        why = suggestion["why"]
        return f"QUEUED for analyst: {action} {target} ({why})"
    return f"DONE: {action} {target}"

s1 = {"action": "add_note", "target": "INC-2041",
      "why": "summary of related alerts"}
s2 = {"action": "disable_account", "target": "cfo@corp.example",
      "why": "impossible travel login"}
print(handle(s1))
print(handle(s2))
print(handle(s2, analyst_approved=True))
