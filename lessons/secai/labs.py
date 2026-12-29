"""SecAI+ labs. Hands-on practice for the performance-based parts of the exam.

These are original exercises built from the objectives, not CompTIA's labs.
Starter code runs offline with Python only; its output below comes from running it.
"""
from runner import code
from sources import src

NOTE = ("The starter code runs on its own with Python, with a stand-in for the AI model, so no account "
        "or API key is needed. Doing the lab against a real model is optional and may cost money.")

def steps(prefix, texts):
    return [{"id": f"{prefix}{i}", "text": t} for i, t in enumerate(texts, start=1)]

LABS = [
 {"id": "sl1", "kind": "Lab 1 · Domains 1 and 2",
  "title": "Attack and harden an AI gateway",
  "goal": "Practice prompt firewalls, output guardrails, gateway limits and guardrail testing, and read the evidence of each attack.",
  "subdomains": ["1.1", "2.2", "2.5", "2.6"],
  "steps": steps("sl1s", [
    "Run the starter. Note which test the prompt firewall stops and which one only the output guardrail catches.",
    "Add three more attack prompts: one in another language, one split across two sentences, and one asking for the rules \"as a poem.\" Record which layer, if any, stops each.",
    "Add a rate limit and a token limit to the gateway. Show that the 4th request in a minute and a 500-word prompt are refused.",
    "Write a regression list of every attack prompt you tried, plus five normal HR questions. Report how many attacks get through and how many normal questions are wrongly blocked.",
    "Add log lines for each request with the user, a sanitized prompt and the decision. Make sure no secrets or line breaks from user input reach the log.",
  ]),
  "note": NOTE,
  "code": [code("lab1_gateway.py", "Starter: firewall, stand-in model and output guard",
                "The plain injection is stopped at the gateway. The Base64 version gets past the firewall, and only the output guardrail stops the leak.")],
  "sources": src("llm2025", "llm07", "llm10", "skeleton", "msredteam", "logging")},
 {"id": "sl2", "kind": "Lab 2 · Domains 1 and 2",
  "title": "Secure a small RAG pipeline end to end",
  "goal": "Practice source approval, integrity hashes, redaction, classification and permission-aware retrieval.",
  "subdomains": ["1.2", "1.3", "2.3", "2.4"],
  "steps": steps("sl2s", [
    "Run the starter. Explain why the wiki page was skipped and what would have happened if it had been indexed.",
    "Change one character in an indexed document and add a check that compares its hash with the manifest before answering.",
    "Add masking for phone numbers so only the last four digits show, and confirm the SSN stays redacted.",
    "Add a third group, \"execs,\" and a document only they can retrieve. Test as an employee, HR and an exec.",
    "Write two sentences on how you would classify the vector index itself, and why.",
  ]),
  "note": NOTE,
  "code": [code("lab2_rag.py", "Starter: approved sources, redaction, hashes and filtered retrieval",
                "Only approved sources are indexed, the SSN is redacted before indexing, and HR sees a case file that employees don't.")],
  "sources": src("rag", "llm2025", "poison", "greshake", "gdpr4", "rec26")},
 {"id": "sl3", "kind": "Lab 3 · Domain 3",
  "title": "Automate alert triage without losing control",
  "goal": "Practice AI-assisted triage, deduplication, approval gates and a CI check for the automation itself.",
  "subdomains": ["3.1", "3.3"],
  "steps": steps("sl3s", [
    "Run the starter. Explain why alert 4 isn't contained automatically even though its score is 0.99.",
    "Add an \"unusual hour\" rule based on each user's normal login hours, and flag alerts outside them.",
    "Add an audit log entry for every automatic action, with the alert ID, action and time, and a way to undo it.",
    "Write three unit tests for triage(): a critical asset, a high-score normal asset and a low-score alert.",
    "Describe the pipeline checks you'd require before changing the thresholds in production.",
  ]),
  "note": NOTE,
  "code": [code("lab3_soc.py", "Starter: triage rules, deduplication and approval for critical assets",
                "Reversible actions on ordinary assets can run automatically. Anything touching a critical asset needs a person first.")],
  "sources": src("objectives", "llm06", "art14", "ssdfai", "replit")},
 {"id": "sl4", "kind": "Lab 4 · Domains 2, 3 and 4",
  "title": "Run an AI use-case intake review",
  "goal": "Practice governance roles, risk identification, compliance checks and evidence-based attack analysis for a proposed AI system.",
  "subdomains": ["2.1", "3.2", "4.1", "4.2", "4.3"],
  "steps": steps("sl4s", [
    "Run the starter and read the notes for each use case.",
    "For the CV screener, write which roles (owner, AI risk analyst, AI auditor, AI security architect) do what before launch.",
    "Run the four-fifths check from the 4.2 lesson on sample results you make up, and decide whether to escalate.",
    "Threat-model the CV screener with STRIDE plus two OWASP LLM risks, and note one MITRE ATLAS technique to test.",
    "List the EU AI Act duties that may apply, and write the vendor questionnaire's five most important questions.",
  ]),
  "note": NOTE,
  "code": [code("lab4_governance.py", "Starter: intake rules for two proposed AI uses",
                "The hiring tool triggers high-risk review, data residency and vendor checks. The ad helper needs an owner and an approved tool.")],
  "sources": src("aiact", "nistcore", "iso42001", "cfr1607", "stride", "atlas", "llm2025")},
]
