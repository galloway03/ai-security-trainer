# An orchestration harness decides what an agent may do.
# The model only proposes; the harness enforces.
ALLOWED = {"search_kb": "low", "draft_reply": "low",
           "issue_refund": "high"}
MAX_STEPS = 4

def run(plan, guardrail_up=True, approver=None):
    for step, action in enumerate(plan, 1):
        if step > MAX_STEPS:
            return "halt: step limit reached"
        risk = ALLOWED.get(action)
        if risk is None:
            return f"halt: '{action}' isn't an allowed action"
        if risk == "high" and not guardrail_up:
            return f"halt: guardrail down, '{action}' fails closed"
        if risk == "high" and not (approver and approver(action)):
            return f"waiting: '{action}' needs human approval"
        print(f"  step {step}: {action}")
    return "done"

print(run(["search_kb", "draft_reply"]))
print(run(["search_kb", "delete_account"]))
print(run(["search_kb", "issue_refund"]))
print(run(["issue_refund"], guardrail_up=False))
print(run(["search_kb", "issue_refund"], approver=lambda a: True))
