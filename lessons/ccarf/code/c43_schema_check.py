# A schema guarantees shape, not truth. Check both.
schema = {"invoice_no": str, "total": float, "currency": str}
reply = {"invoice_no": "INV-881", "total": 1290.0, "currency": "USD"}
source = "Invoice INV-881 ... Total due: 1,920.00 USD"

shape_ok = (set(reply) == set(schema) and
            all(isinstance(reply[k], t) for k, t in schema.items()))
print("schema valid:", shape_ok)
value_ok = f"{reply['total']:,.2f}" in source
print("total appears in source:", value_ok, "-> needs review"
      if not value_ok else "")
