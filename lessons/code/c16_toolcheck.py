# Enforce tool permissions in code, outside the model.
import json

POLICY = {
    "lookup_order": {"max_args": {"order_id"}},
    "refund": {"max_args": {"order_id", "amount"},
               "limit": 100, "needs_human_over": 50},
}

def authorize(call_json):
    call = json.loads(call_json)
    name, args = call.get("tool"), call.get("args", {})
    rule = POLICY.get(name)
    if rule is None:
        return "DENY: tool not on allowlist"
    if set(args) - rule["max_args"]:
        return "DENY: unexpected arguments"
    if name == "refund":
        if args["amount"] > rule["limit"]:
            return "DENY: over hard limit"
        if args["amount"] > rule["needs_human_over"]:
            return "HOLD: needs human approval"
    return "ALLOW"

for c in ['{"tool":"lookup_order","args":{"order_id":"A1"}}',
          '{"tool":"refund","args":{"order_id":"A1","amount":75}}',
          '{"tool":"refund","args":{"order_id":"A1","amount":5000}}',
          '{"tool":"delete_customer","args":{"id":"7"}}']:
    print(authorize(c), "<-", c)
