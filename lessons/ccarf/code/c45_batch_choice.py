# Batch or not? Batches cost 50% less but can take up to 24 hours.
jobs = [("nightly report on 40k tickets", 40_000, 24),
        ("chat reply to a customer", 1, 0.01),
        ("pre-merge review blocking a deploy", 1, 0.2)]
PRICE = 0.003                                 # made-up $ per request
for name, n, hours_ok in jobs:
    batch = hours_ok >= 24
    cost = n * PRICE * (0.5 if batch else 1)
    print(f"{name:36} -> {'batch' if batch else 'real time'}"
          f" (${cost:,.2f})")
# Match results back by custom_id, never by position.
results = {"req-2": "ok", "req-1": "ok"}
print("req-1 result:", results["req-1"])
