# Give each agent only the tools its role needs.
ALL = ["web_search", "fetch_page", "read_doc", "summarize",
       "write_report", "send_email", "delete_file", "run_sql"]
ROLES = {"searcher": ["web_search", "fetch_page"],
         "analyst": ["read_doc", "summarize"],
         "writer": ["write_report"]}

for role, allowed in ROLES.items():
    blocked = [t for t in ALL if t not in allowed]
    print(f"{role:8} gets {allowed}; hidden: {len(blocked)} tools")
# tool_choice: "auto" lets Claude decide; "tool" forces one tool,
# e.g. {"type": "tool", "name": "write_report"} for the final step.
