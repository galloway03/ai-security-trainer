# Keep critical facts in a fixed block and trim bulky tool output.
facts = {"customer": "C-881", "order": "ORD-1234", "refund_cap": 200}
tool_output = {"order": "ORD-1234", "status": "delivered",
               "items": ["sku-%d" % i for i in range(40)],
               "warehouse_log": "x" * 3000}
KEEP = ["order", "status"]
trimmed = {k: tool_output[k] for k in KEEP}
before = len(str(tool_output)); after = len(str(trimmed))
print(f"tool output {before} chars -> {after} chars")
block = "\n".join(f"{k}: {v}" for k, v in facts.items())
print("KEY FACTS (sent every turn):\n" + block)
