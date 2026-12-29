# Prompt chaining: fixed steps. Dynamic decomposition: new subtasks
# appear based on what earlier steps found.
def chain(doc):
    steps = ["extract", "translate", "summarize"]
    return [f"{s}({doc})" for s in steps]

def dynamic(goal):
    queue, done = [goal], []
    found = {"audit login flow": ["check SSO", "check password reset"],
             "check password reset": ["test token expiry"]}
    while queue:
        task = queue.pop(0)
        done.append(task)
        queue += found.get(task, [])      # follow what was learned
    return done

print("chain:")
for s in chain("invoice.pdf"):
    print("  ", s)
print("dynamic:")
for s in dynamic("audit login flow"):
    print("  ", s)
