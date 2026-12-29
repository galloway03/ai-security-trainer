# Lab 4 starter: a use-case intake that applies governance rules.
use_cases = [
    {"name": "CV screener", "decides_about_people": True,
     "data": "personal", "tool": "VendorX", "sanctioned": True,
     "region": "us-east", "owner": "HR director"},
    {"name": "Ad copy helper", "decides_about_people": False,
     "data": "public", "tool": "FreeChat", "sanctioned": False,
     "region": "unknown", "owner": ""},
]
EU_REGIONS = {"eu-west", "eu-central"}

def review(uc):
    notes = []
    if not uc["owner"]:
        notes.append("needs a named owner")
    if not uc["sanctioned"]:
        notes.append("unsanctioned tool: offer approved alternative")
    if uc["decides_about_people"]:
        notes.append("high-risk review: bias tests, human oversight")
    if uc["data"] == "personal" and uc["region"] not in EU_REGIONS:
        notes.append("data residency check for EU personal data")
    if uc["tool"] == "VendorX":
        notes.append("third-party evaluation: questionnaire, ISO 42001")
    return notes or ["ok"]

for uc in use_cases:
    print(uc["name"])
    for n in review(uc):
        print("  -", n)
