# A first-pass triage of an AI use-case inventory.
# It flags entries for legal review; it doesn't decide
# the legal category. Areas are a simplified subset of
# EU AI Act Annex III.
ANNEX_III_HINTS = {
    "employment": "Annex III point 4 (employment)",
    "credit": "Annex III point 5(b) (creditworthiness)",
    "education": "Annex III point 3 (education)",
}
inventory = [
    {"id": "UC-01", "name": "Resume screening assistant",
     "area": "employment", "owner": "HR Ops",
     "interacts_with_people": False},
    {"id": "UC-02", "name": "Website support chatbot",
     "area": "customer service", "owner": "",
     "interacts_with_people": True},
    {"id": "UC-03", "name": "Meeting note summarizer",
     "area": "productivity", "owner": "IT",
     "interacts_with_people": False},
]
for uc in inventory:
    flags = []
    if uc["area"] in ANNEX_III_HINTS:
        hint = ANNEX_III_HINTS[uc["area"]]
        flags.append("possible high-risk: " + hint)
    if uc["interacts_with_people"]:
        flags.append("transparency: tell users it's AI (Art. 50)")
    if not uc["owner"]:
        flags.append("GAP: no accountable owner")
    print(uc["id"], uc["name"])
    for f in flags or ["no flags; record and review yearly"]:
        print("   -", f)
