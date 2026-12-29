# Find tool descriptions that overlap so much Claude may confuse them.
tools = {
    "get_customer": "Look up a customer account and their details",
    "lookup_order": "Look up an order and its customer details",
    "get_customer_v2": ("Find a customer by email or phone. Returns id, "
                        "name, tier. Not for orders: use lookup_order."),
}
def words(text):
    return {w.strip(".,:").lower() for w in text.split() if len(w) > 3}

names = list(tools)
for i, a in enumerate(names):
    for b in names[i + 1:]:
        wa, wb = words(tools[a]), words(tools[b])
        share = len(wa & wb) / len(wa | wb)
        flag = "  <- rewrite one" if share > 0.3 else ""
        print(f"{a} vs {b}: overlap {share:.0%}{flag}")
