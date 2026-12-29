# Path-scoped rules load only when Claude works on matching files.
import fnmatch
rules = {
    "api.md": ["src/api/**/*.py"],
    "tests.md": ["**/test_*.py"],
    "style.md": [],                    # no paths: loads at launch
}
def active(path):
    out = []
    for rule, globs in rules.items():
        if not globs or any(fnmatch.fnmatch(path, g) for g in globs):
            out.append(rule)
    return out

for path in ["src/api/v1/orders.py", "tests/test_orders.py",
             "README.md"]:
    print(f"{path:22} -> {active(path)}")
