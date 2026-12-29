# Catch look-alike sender domains and force a call-back check.
def distance(a, b):
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1,
                           prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

TRUSTED = ["contoso.com", "fabrikam.com"]
requests = [("cfo@contoso.com", "change bank details"),
            ("cfo@cont0so.com", "urgent wire transfer"),
            ("ap@fabrikam.co", "new invoice")]
for sender, ask in requests:
    dom = sender.split("@")[1]
    close = [t for t in TRUSTED if 0 < distance(dom, t) <= 2]
    risky = close or "bank" in ask or "wire" in ask
    verdict = "verify by call-back" if risky else "normal flow"
    why = f" ~{close[0]}" if close else ""
    print(f"{sender}: {ask} -> {verdict}{why}")
