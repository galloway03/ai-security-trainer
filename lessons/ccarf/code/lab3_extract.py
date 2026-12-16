# Lab 3 starter: validate an extraction, retry with the specific
# errors, and know when a retry can't help. FakeClaude stands in
# for a tool_use extraction call.
REQUIRED = ["invoice_no", "stated_total", "line_items"]

def validate(x, source_text):
    errs = []
    for f in REQUIRED:
        if f not in x:
            errs.append(f"missing field: {f}")
    if errs:
        return errs
    calc = round(sum(i["amount"] for i in x["line_items"]), 2)
    if calc != x["stated_total"]:
        errs.append(f"line items sum to {calc}, "
                    f"stated_total is {x['stated_total']}")
    if x.get("po_number") is None and "PO" in source_text:
        errs.append("po_number is null but the document mentions a PO")
    return errs

class FakeClaude:
    def __init__(self, attempts):
        self.attempts = list(attempts)
    def extract(self, doc, feedback=None):
        return self.attempts.pop(0)

doc = "Invoice 1042. Widgets 30.00, Bolts 12.50. Total 42.50."
claude = FakeClaude([
    {"invoice_no": "1042", "stated_total": 42.5, "po_number": None,
     "line_items": [{"name": "Widgets", "amount": 30.0},
                    {"name": "Bolts", "amount": 2.5}]},     # misread
    {"invoice_no": "1042", "stated_total": 42.5, "po_number": None,
     "line_items": [{"name": "Widgets", "amount": 30.0},
                    {"name": "Bolts", "amount": 12.5}]},
])

result = claude.extract(doc)
for attempt in (1, 2):
    errors = validate(result, doc)
    print(f"attempt {attempt}: {errors or 'valid'}")
    if not errors:
        break
    # Retry: send the document, the failed output and the errors.
    result = claude.extract(doc, feedback={"failed": result,
                                           "errors": errors})
# po_number stays null: it isn't in the source, and a null is
# better than a made-up value. Retrying can't add missing facts.
print("po_number:", result["po_number"])
