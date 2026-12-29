# Build a few-shot prompt and check replies follow the example format.
import re
examples = [("Card declined twice", "billing | high"),
            ("How do I reset MFA?", "account | low")]
prompt = "Classify each ticket as category | priority.\n"
prompt += "".join(f"Ticket: {t}\nAnswer: {a}\n" for t, a in examples)
prompt += "Ticket: Refund not received after 14 days\nAnswer:"
print(prompt)

FORMAT = re.compile(r"^[a-z]+ \| (low|medium|high)$")
for reply in ["billing | high", "It is billing, priority high"]:
    print(repr(reply), "->", "ok" if FORMAT.match(reply) else "reject")
