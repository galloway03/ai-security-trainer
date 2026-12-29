"""SecAI+ (CY0-001) pack foundation: exam facts, domains and objectives.

Exam facts: CompTIA's SecAI+ page (checked December 2026).
Domains, weights and objective titles: CompTIA SecAI+ CY0-001 exam objectives, document version 2.0.
Book chapters: the published contents of the Sybex CompTIA SecAI+ Study Guide (Chapple and Nwanganga, 2026),
as listed in the Penn Libraries catalog. Only chapter titles are used; no book text.
No ISC2 or Anthropic exam content belongs in this pack.
"""
OBJ = {"id": "secai-objectives", "title": "CompTIA SecAI+ Certification Exam Objectives, Exam CY0-001 (document version 2.0)",
       "authors": "CompTIA", "publisher": "CompTIA", "date": "2025"}
BOOK = {"id": "sybex-secai", "title": "CompTIA SecAI+ Study Guide: Exam CY0-001",
        "authors": "Mike Chapple and Fred Nwanganga", "publisher": "Sybex (Wiley)", "date": "2026-04",
        "isbn": "978-1-394-36807-5"}

EXAM = {"itemCount": 60, "timeLimitMinutes": 60, "allowBack": True, "allowFlag": True, "passingPercent": None,
        "kind": "skills",
        "notes": "Up to 60 multiple-choice and performance-based questions in 60 minutes. "
                 "Pass mark: 600 on a scale of 100–900. Exam V1 launched February 17, 2026, in English and Japanese. "
                 "CompTIA recommends 3–4 years in IT and 2+ years of hands-on cybersecurity. "
                 "CompTIA's page doesn't say whether you can go back to earlier questions, so practice exams here let you. "
                 "Practice exams here use 60 questions; the real exam can have fewer."}

DOMAINS = [
 {"id": "D1", "name": "Basic AI Concepts Related to Cybersecurity", "weight": 17, "subdomains": [
   {"id": "1.1", "name": "Compare and contrast various AI types and techniques used in cybersecurity"},
   {"id": "1.2", "name": "Explain the importance of data security in relation to AI"},
   {"id": "1.3", "name": "Explain the importance of security throughout the life cycle of AI"}]},
 {"id": "D2", "name": "Securing AI Systems", "weight": 40, "subdomains": [
   {"id": "2.1", "name": "Given a scenario, use AI threat-modeling resources"},
   {"id": "2.2", "name": "Given a set of requirements, implement security controls for AI systems"},
   {"id": "2.3", "name": "Given a scenario, implement appropriate access controls for AI systems"},
   {"id": "2.4", "name": "Given a scenario, implement data security controls for AI systems"},
   {"id": "2.5", "name": "Given a scenario, implement monitoring and auditing for AI systems"},
   {"id": "2.6", "name": "Given a scenario, analyze the evidence of an attack and suggest compensating controls for AI systems"}]},
 {"id": "D3", "name": "AI-assisted Security", "weight": 24, "subdomains": [
   {"id": "3.1", "name": "Given a scenario, use AI-enabled tools to facilitate security tasks"},
   {"id": "3.2", "name": "Explain how AI enables or enhances attack vectors"},
   {"id": "3.3", "name": "Given a scenario, use AI to automate security tasks"}]},
 {"id": "D4", "name": "AI Governance, Risk, and Compliance", "weight": 19, "subdomains": [
   {"id": "4.1", "name": "Explain organizational governance structures that support AI"},
   {"id": "4.2", "name": "Explain risks associated with AI"},
   {"id": "4.3", "name": "Summarize the impact of compliance on business use and development of AI"}]},
]

# Book chapter for each objective, matched by the chapter titles and topics in the published contents.
CHAPTER = {
 "1.1": "Chapter 1: AI in Cybersecurity",
 "1.2": "Chapter 2: Security and the AI Life Cycle", "1.3": "Chapter 2: Security and the AI Life Cycle",
 "2.1": "Chapter 3: AI Threats and Attacks", "2.6": "Chapter 3: AI Threats and Attacks",
 "2.2": "Chapter 4: AI Security Controls", "2.3": "Chapter 4: AI Security Controls", "2.4": "Chapter 4: AI Security Controls",
 "2.5": "Chapter 5: AI Monitoring and Auditing",
 "3.2": "Chapter 6: AI-Enhanced Attacks",
 "3.1": "Chapter 7: Enabling Security With AI", "3.3": "Chapter 7: Enabling Security With AI",
 "4.1": "Chapter 8: AI Governance, Risk, and Compliance", "4.2": "Chapter 8: AI Governance, Risk, and Compliance",
 "4.3": "Chapter 8: AI Governance, Risk, and Compliance",
}
_SUB = {s["id"]: (d, s["name"]) for d in DOMAINS for s in d["subdomains"]}

def refs(sid):
    """Where to find an objective: the objectives document and the study guide chapter."""
    d, name = _SUB[sid]
    return [{"id": OBJ["id"], "chapter": f"Domain {d['id'][1]}.0: {d['name']}", "section": f"Objective {sid}: {name}"},
            {"id": BOOK["id"], "chapter": int(CHAPTER[sid].split(":")[0].split()[1]), "chapterTitle": CHAPTER[sid].split(": ", 1)[1]}]
