# A subagent sees only the prompt it is given. Check the handoff
# carries everything the task needs before spawning it.
REQUIRED = ["goal", "scope", "already_known", "output_format"]

def build_prompt(task):
    missing = [k for k in REQUIRED if not task.get(k)]
    if missing:
        return None, missing
    text = "\n".join(f"{k.upper()}: {task[k]}" for k in REQUIRED)
    return text, []

vague = {"goal": "research the chip shortage"}
clear = {"goal": "chip shortage effects on carmakers",
         "scope": "2024-2025, Europe only",
         "already_known": "2021 crisis covered by another agent",
         "output_format": "bullets with source URL and date"}
for name, task in (("vague", vague), ("clear", clear)):
    prompt, missing = build_prompt(task)
    print(name, "->", "missing " + ", ".join(missing) if missing
          else "ready:\n" + prompt)
