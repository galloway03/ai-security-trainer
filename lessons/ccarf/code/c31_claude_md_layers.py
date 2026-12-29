# Which CLAUDE.md files apply? User and project files load at start.
# A subfolder's file loads when Claude works in that folder.
files = {
    "~/.claude/CLAUDE.md": "personal: short answers",   # only on you
    "./CLAUDE.md": "team: run npm test before commits",  # in git
    "./CLAUDE.local.md": "mine: use port 3001",          # not in git
    "./api/CLAUDE.md": "api: every route needs auth",
}
def loaded(working_in):
    out = []
    for path, rule in files.items():
        folder = path.rsplit("/", 1)[0]
        if folder in ("~/.claude", ".") or working_in.startswith(
                folder.lstrip("./")):
            out.append(f"{path}: {rule}")
    return out

for where in ("web/app.js", "api/orders.js"):
    print(f"editing {where}:")
    for line in loaded(where):
        print("  ", line)
print("A new teammate gets ./CLAUDE.md and ./api/CLAUDE.md from git,")
print("but not your ~/.claude/CLAUDE.md or CLAUDE.local.md.")
