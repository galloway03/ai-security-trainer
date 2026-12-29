# Escalate on clear triggers, not on the model's mood.
def escalate(msg, policy_covers, attempts):
    if "human" in msg.lower() or "agent" in msg.lower():
        return "yes: customer asked for a person"
    if not policy_covers:
        return "yes: policy doesn't cover this case"
    if attempts >= 2:
        return "yes: no progress after 2 tries"
    return "no: keep helping"

cases = [("Can I talk to a human?", True, 0),
         ("Bereavement fare refund after travel?", False, 0),
         ("Still wrong address", True, 2),
         ("Where is my parcel?", True, 0)]
for c in cases:
    print(f"{c[0]}\n  -> {escalate(*c)}")
