# Trace which datasets and models hold a person's data.
# Lineage records say what each artifact was built from.
LINEAGE = {
    "crm_export_2025": {"from": [], "label": "Confidential",
                        "has_personal_data": True},
    "tickets_clean": {"from": ["crm_export_2025"]},
    "ticket_embeddings": {"from": ["tickets_clean"]},
    "support_model_v3": {"from": ["tickets_clean"]},
    "faq_model_v1": {"from": ["public_faq"]},
    "public_faq": {"from": [], "label": "Public",
                   "has_personal_data": False},
}

def label(name):
    # A derived artifact inherits the strictest source label.
    order = ["Public", "Internal", "Confidential"]
    node = LINEAGE[name]
    labels = [node.get("label", "Public")]
    labels += [label(src) for src in node["from"]]
    return max(labels, key=order.index)

def built_from(name, source):
    srcs = LINEAGE[name]["from"]
    return source in srcs or any(built_from(s, source)
                                 for s in srcs)

print("Erasure request touches crm_export_2025. Affected:")
for name in LINEAGE:
    if built_from(name, "crm_export_2025"):
        print(f"  {name:<18} label: {label(name)}")
