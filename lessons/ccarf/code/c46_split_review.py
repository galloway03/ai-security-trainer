# Split a big review into focused passes, then add a fresh check
# that never saw the author's reasoning.
files = {"auth.py": ["no rate limit on login"],
         "db.py": ["query built from user input"],
         "ui.py": []}
per_file = {f: issues for f, issues in files.items()}

def cross_file_pass(found):            # stand-in for a 2nd instance
    if found["auth.py"] and found["db.py"]:
        return ["login input reaches db query unchecked"]
    return []

for f, issues in per_file.items():
    print(f"pass on {f}: {issues or 'clean'}")
print("integration pass:", cross_file_pass(per_file))
