# Two runtime detections: token use far above an identity's
# baseline, and secret-looking strings in model output.
import re, statistics
history = {"svc-chat": [41e3, 39e3, 44e3, 40e3, 43e3, 42e3],
           "svc-batch": [9e3, 11e3, 10e3, 12e3, 8e3, 10e3]}
today = {"svc-chat": 45e3, "svc-batch": 310e3}

for ident, past in history.items():
    limit = statistics.mean(past) + 3 * statistics.stdev(past)
    flag = today[ident] > limit
    print(f"{ident}: {today[ident]:,.0f} tokens "
          f"(limit {limit:,.0f}) {'ALERT' if flag else 'ok'}")

SECRETS = {"aws_key": r"AKIA[0-9A-Z]{16}",
           "private_key": r"-----BEGIN [A-Z ]*PRIVATE KEY-----"}
output = "Sure! Use AKIAABCDEFGHIJKLMNOP to connect."
for name, pat in SECRETS.items():
    if re.search(pat, output):
        print("Output blocked: looks like", name)
