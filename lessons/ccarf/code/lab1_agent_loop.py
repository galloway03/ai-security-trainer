# Lab 1 starter: an agentic loop driven by stop_reason, with a
# hook-style gate in code and structured tool errors. FakeClaude stands
# in for the Messages API so this runs offline.
class FakeClaude:
    """Replays a scripted conversation, one response per call."""
    def __init__(self, script):
        self.script = list(script)
    def create(self, messages):
        return self.script.pop(0)

def tool_use(name, args, tid):
    return {"stop_reason": "tool_use", "content": [
        {"type": "tool_use", "id": tid, "name": name, "input": args}]}

verified = set()           # customer IDs that get_customer returned

def pre_tool_hook(name, args):
    """Runs before every tool call, like a PreToolUse hook.
    Code enforces these rules; the prompt can't be talked out of them."""
    if name == "process_refund":
        if args["customer_id"] not in verified:
            return {"isError": True, "errorCategory": "validation",
                    "isRetryable": False,
                    "message": "Verify the customer first."}
        if args["amount"] > 500:          # business rule threshold
            return {"isError": True, "errorCategory": "business",
                    "isRetryable": False,
                    "message": "Over $500: escalated to a human."}
    return None                            # allow

def run_tool(name, args):
    blocked = pre_tool_hook(name, args)
    if blocked:
        return blocked
    if name == "get_customer":
        verified.add("C-17")
        return {"customer_id": "C-17", "verified": True}
    if name == "process_refund":
        return {"refund_id": "R-88", "status": "issued"}

claude = FakeClaude([
    tool_use("process_refund", {"customer_id": "C-17",
                                "amount": 40}, "t1"),
    tool_use("get_customer", {"email": "ana@example.com"}, "t2"),
    tool_use("process_refund", {"customer_id": "C-17",
                                "amount": 40}, "t3"),
    {"stop_reason": "end_turn",
     "content": [{"type": "text",
                  "text": "Your $40 refund is on its way."}]},
])

messages = [{"role": "user", "content": "Refund my $40 order."}]
while True:
    reply = claude.create(messages)
    messages.append({"role": "assistant", "content": reply["content"]})
    if reply["stop_reason"] != "tool_use":   # end_turn: we're done
        print("Final:", reply["content"][0]["text"])
        break
    results = []
    for block in reply["content"]:
        if block["type"] == "tool_use":
            out = run_tool(block["name"], block["input"])
            print(f"{block['name']:<15} -> {out}")
            results.append({"type": "tool_result",
                            "tool_use_id": block["id"],
                            "content": str(out),
                            "is_error": bool(out.get("isError"))})
    messages.append({"role": "user", "content": results})

# The same hook stops a large refund before the tool runs:
print("Hook test:", pre_tool_hook("process_refund",
                                  {"customer_id": "C-17",
                                   "amount": 900})["message"])
