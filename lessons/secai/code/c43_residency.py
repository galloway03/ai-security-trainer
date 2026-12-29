# Check AI data flows against a data residency policy.
POLICY = {"customer-eu": {"eu-west", "eu-central"},
          "internal": {"eu-west", "us-east"}}
flows = [("customer-eu", "translation API", "eu-central"),
         ("customer-eu", "summarizer API", "us-east"),
         ("internal", "code assistant", "us-east")]
for data, service, region in flows:
    ok = region in POLICY[data]
    msg = "allowed" if ok else "BLOCK: region not allowed"
    print(f"{data:12} -> {service:16} in {region:10} {msg}")
