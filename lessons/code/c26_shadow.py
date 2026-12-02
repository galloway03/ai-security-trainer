# Spot unapproved generative AI use in web proxy logs.
# Each line: user, department, destination host, bytes sent
LOG = """\
ana,Finance,api.openai.com,48210
ben,Sales,copilot.example-corp.com,1200
ana,Finance,api.openai.com,51877
cho,Legal,gemini.google.com,930
dev,IT,claude.ai,2210
cho,Legal,gemini.google.com,88412"""
GENAI = {"api.openai.com", "chatgpt.com", "claude.ai",
         "gemini.google.com"}
APPROVED = {"copilot.example-corp.com", "claude.ai"}

usage = {}
for line in LOG.splitlines():
    user, dept, host, sent = line.split(",")
    if host in GENAI and host not in APPROVED:
        key = (dept, host)
        usage[key] = usage.get(key, 0) + int(sent)

for (dept, host), sent in sorted(usage.items()):
    print(f"{dept:<8} {host:<18} {sent / 1000:6.1f} KB sent")
print("Next step: talk to these teams and offer an approved tool.")
