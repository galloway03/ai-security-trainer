# Attribute-based checks for agent tool calls. Read and
# write are separate tools; irreversible actions need
# approval, and production needs a production role.
TOOLS = {"db.read": {"writes": False, "irreversible": False},
         "db.update": {"writes": True, "irreversible": False},
         "db.drop_table": {"writes": True, "irreversible": True}}

def decide(agent, tool, env):
    t = TOOLS[tool]
    if t["writes"] and "writer" not in agent["roles"]:
        return "deny: agent has read-only role"
    if env == "prod" and t["writes"] and not agent["prod"]:
        return "deny: no production write access"
    if t["irreversible"]:
        return "hold: needs human approval"
    return "allow"

helper = {"name": "code-helper", "roles": ["reader"], "prod": False}
fixer = {"name": "data-fixer", "roles": ["reader", "writer"],
         "prod": False}
for agent in (helper, fixer):
    for tool, env in [("db.read", "prod"), ("db.update", "dev"),
                      ("db.update", "prod"),
                      ("db.drop_table", "dev")]:
        print(f"{agent['name']:<11} {tool:<13} {env:<4} "
              f"{decide(agent, tool, env)}")
