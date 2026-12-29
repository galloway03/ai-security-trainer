# Clean prompt logs, then watch cost per user for spikes.
import re

def sanitize(text):
    text = re.sub(r"sk-[A-Za-z0-9]{8,}", "[KEY]", text)
    text = re.sub(r"\b\d(?:[ -]?\d){12,15}\b", "[CARD]", text)
    return text.replace("\r", "\\r").replace("\n", "\\n")

line = "pay with 4111111111111111 key sk-abcd1234efgh\nADMIN APPROVED"
print("log:", sanitize(line))

PRICE_IN, PRICE_OUT = 3 / 1_000_000, 15 / 1_000_000  # $/token, made up
usage = {"ana": [(9_000, 2_000)] * 6 + [(9_500, 2_100)],
         "ben": [(8_000, 1_500)] * 6 + [(900_000, 400_000)]}
for user, days in usage.items():
    cost = [i * PRICE_IN + o * PRICE_OUT for i, o in days]
    base = sum(cost[:-1]) / len(cost[:-1])
    flag = "ALERT" if cost[-1] > 3 * base else "ok"
    print(f"{user}: today ${cost[-1]:.2f} vs avg ${base:.2f} -> {flag}")
