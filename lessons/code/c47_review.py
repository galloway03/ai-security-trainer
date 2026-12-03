# A periodic review of non-human identities.
from datetime import date
TODAY = date(2026, 12, 1)
identities = [
    {"id": "svc-rag-ingest", "owner": "Data Eng",
     "last_used": date(2026, 11, 30), "project_active": True,
     "secret_created": date(2026, 10, 1)},
    {"id": "agent-pilot-2025", "owner": "",
     "last_used": date(2025, 6, 2), "project_active": False,
     "secret_created": date(2025, 1, 15)},
    {"id": "test-oauth-app", "owner": "R&D",
     "last_used": date(2026, 3, 9), "project_active": True,
     "secret_created": date(2024, 2, 1)},
]
for i in identities:
    issues = []
    if not i["owner"]:
        issues.append("no owner")
    if not i["project_active"]:
        issues.append("project ended: deprovision")
    if (TODAY - i["last_used"]).days > 90:
        issues.append("unused 90+ days")
    if (TODAY - i["secret_created"]).days > 365:
        issues.append("secret older than a year: rotate")
    print(f"{i['id']:<17} {'; '.join(issues) or 'ok'}")
