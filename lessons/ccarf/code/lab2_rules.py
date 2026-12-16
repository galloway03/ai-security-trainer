# Lab 2 helper: which .claude/rules/ files load when Claude
# reads or edits a given file?
# Each rule's frontmatter "paths" holds glob patterns; a rule with
# no paths loads at launch. glob.translate needs Python 3.13+.
# Python's glob is close to, not the same as, Claude Code's: there
# a bare "*.md" matches .md files in any folder.
import glob, re

RULES = {
    "testing.md": ["**/*.test.*"],
    "api-conventions.md": ["src/api/**/*"],
    "terraform.md": ["terraform/**/*"],
    "style.md": None,                       # no paths: always loads
}

def loads(rule_paths, file):
    if rule_paths is None:
        return True
    return any(re.fullmatch(glob.translate(p, recursive=True,
                                          include_hidden=True), file)
               for p in rule_paths)

for edited in ["src/api/orders/handler.ts",
               "src/ui/Button.test.tsx",
               "terraform/prod/main.tf",
               "README.md"]:
    active = [name for name, pats in RULES.items()
              if loads(pats, edited)]
    print(f"{edited:<27} -> {', '.join(active)}")
