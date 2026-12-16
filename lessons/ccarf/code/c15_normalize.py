# A PostToolUse-style step: make dates and statuses from different
# tools look the same before Claude reads them.
from datetime import datetime, timezone

STATUS = {0: "open", 1: "shipped", 2: "refunded"}

def normalize(tool, result):
    out = dict(result)
    when = out.pop("ts", None) or out.pop("updated", None)
    if isinstance(when, (int, float)):                 # Unix seconds
        when = datetime.fromtimestamp(when, timezone.utc).isoformat()
    out["updated_utc"] = when
    if isinstance(out.get("status"), int):             # numeric code
        out["status"] = STATUS.get(out["status"], "unknown")
    return out

raw = [("orders_api", {"id": "A1", "ts": 1767225600, "status": 1}),
       ("billing_mcp", {"id": "B7",
                        "updated": "2026-01-01T00:00:00+00:00",
                        "status": "refunded"})]
for tool, result in raw:
    print(f"{tool:<12}", normalize(tool, result))
