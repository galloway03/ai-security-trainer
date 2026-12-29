# Check a project .mcp.json: secrets must come from ${VARS},
# never be written into the shared file.
import json, re

text = '''{"mcpServers": {
  "github": {"command": "gh-mcp",
             "env": {"GITHUB_TOKEN": "${GITHUB_TOKEN}"}},
  "jira":   {"command": "jira-mcp",
             "env": {"JIRA_TOKEN": "ATATT3xFfGF0abc123"}}}}'''
cfg = json.loads(text)
for name, server in cfg["mcpServers"].items():
    for key, val in server.get("env", {}).items():
        ok = re.fullmatch(r"\$\{[A-Z_]+\}", val) is not None
        print(f"{name}.{key}: {'ok (from env)' if ok else 'HARD-CODED'}")
