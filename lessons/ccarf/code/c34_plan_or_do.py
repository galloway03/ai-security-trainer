# A rough rule for when to plan first instead of editing directly.
def mode(files, unknowns, reversible):
    if files > 3 or unknowns or not reversible:
        return "plan mode first"
    return "edit directly"

tasks = [("fix typo in README", 1, False, True),
         ("migrate auth to OAuth", 14, True, False),
         ("rename one helper", 2, False, True),
         ("change DB schema", 3, False, False)]
for name, files, unknowns, rev in tasks:
    print(f"{name:22} -> {mode(files, unknowns, rev)}")
