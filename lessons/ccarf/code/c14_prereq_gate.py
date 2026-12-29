# Enforce "verify the customer first" in code, not in the prompt.
state = {"verified": False}

def run_tool(name, args):
    if name == "process_refund" and not state["verified"]:
        return {"isError": True, "category": "permission",
                "message": "Verify the customer before refunds."}
    if name == "verify_customer":
        state["verified"] = args.get("pin") == "4417"
        return {"verified": state["verified"]}
    return {"ok": True, "refund": args.get("amount")}

# Claude (stand-in) tries the refund first, then verifies, then retries
for name, args in [("process_refund", {"amount": 40}),
                   ("verify_customer", {"pin": "4417"}),
                   ("process_refund", {"amount": 40})]:
    r = run_tool(name, args)
    print(name, "->", r.get("message") or r)
