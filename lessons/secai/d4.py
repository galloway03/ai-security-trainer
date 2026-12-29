"""SecAI+ Domain 4 lessons: AI Governance, Risk, and Compliance (19%).

Scope follows objectives 4.1-4.3. Facts are checked against the sources in sources.py.
The objectives list AI roles without defining them; role duties here follow common usage.
"""
from runner import code
from sources import src, S

REFS = ["secai-objectives", "sybex-secai"]

def case(title, body, lesson, key, label):
    return {"title": title, "body": body, "lesson": lesson, "source": label, "url": S[key]["url"]}

L = {}

L["4.1"] = {
 "summary": "Governance gives AI an owner, rules and review. Know the structures (an AI Center of Excellence, policies and procedures) and what each AI-related role usually does.",
 "points": [
  "An AI Center of Excellence sets standards, shares expertise, reviews use cases and publishes approved patterns.",
  "Policies say what's allowed (tools, data, reviews, owners); procedures say how to do it.",
  "Building roles: data scientist, data engineer, ML engineer, MLOps engineer, platform engineer, AI architect.",
  "Risk and assurance roles: AI security architect, AI governance engineer, AI risk analyst, AI auditor.",
  "Keep auditors independent of builders, and separate who trains a model from who approves it.",
 ],
 "traps": [
  "Letting the person who found a risk, or the one who built the system, accept it. Risk acceptance belongs to an owner with authority.",
  "Treating a vendor's AI as the vendor's responsibility. The deploying organization stays accountable.",
 ],
 "tip": "Role questions hinge on the verb: builds data pipelines (data engineer), automates deployment and retraining (MLOps), designs security (AI security architect), independently assesses (AI auditor).",
 "references": REFS,
 "sections": [
  {"title": "Who usually does what",
   "body": "The objectives list these roles without defining them. These are common descriptions:",
   "bullets": ["Data scientist: explores data, builds and evaluates models.", "Data engineer: builds the pipelines that move and prepare data.",
               "ML engineer: turns models into reliable production code.", "MLOps engineer: automates deployment, monitoring and retraining.",
               "Platform engineer: runs the compute and serving infrastructure.", "AI architect: designs the overall AI solution.",
               "AI security architect: designs security controls for AI systems.", "AI governance engineer: makes governance enforceable in tools and records.",
               "AI risk analyst: identifies, assesses and tracks AI risks.", "AI auditor: independently checks systems against policy and law."]},
 ],
 "examples": [
  {"title": "Illustrative scenario: the system nobody owned",
   "scenario": "A summarizer starts producing harmful output. IT says it's the business's tool; the business says IT built it.",
   "takeaway": "Every AI system needs a named owner in the inventory, with authority to act."},
 ],
 "cases": [case("An airline held responsible for its chatbot (2024)",
   "In Moffatt v. Air Canada, a tribunal rejected the airline's argument that its website chatbot was responsible for its own statements and ordered it to compensate a customer given wrong information about bereavement fares.",
   "Organizations are accountable for what their AI tells people. Governance has to assign that accountability.",
   "aircanada", "Moffatt v. Air Canada, 2024 BCCRT 149")],
 "code": [code("c41_inventory.py", "Find gaps in an AI inventory",
               "Each AI system needs an owner, a risk level and an approval. The check lists what's missing.")],
 "terms": [
  {"term": "AI Center of Excellence", "definition": "A central team that sets AI standards, shares expertise and reviews use cases."},
  {"term": "AI inventory", "definition": "A register of AI systems with owner, purpose, data and risk level."},
  {"term": "Separation of duties", "definition": "Splitting key steps, such as building and approving, between different people."},
  {"term": "ISO/IEC 42001", "definition": "The certifiable standard for an AI management system."},
 ],
 "check": [
  {"q": "Who should independently assess an AI system's compliance?", "a": "An AI auditor who wasn't involved in building it."},
  {"q": "Which role automates model deployment, monitoring and retraining?", "a": "The MLOps engineer."},
  {"q": "What is usually the first step in setting up AI governance after sponsorship?", "a": "Inventory the AI systems and use cases in place."},
 ],
 "sources": src("objectives", "nistcore", "nistrmf", "iso42001", "dnv", "aircanada"),
}

L["4.2"] = {
 "summary": "Know the responsible AI principles, the main AI risks, and how shadow AI arises and is reduced.",
 "points": [
  "Microsoft's six principles: fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability. The objectives add explainability, consistency and awareness training.",
  "Risks: introduction of bias, accidental data leakage, reputational loss, accuracy and performance, intellectual property, and autonomous systems.",
  "Transparency is openness about the system; explainability is understanding why it gave a result.",
  "Shadow AI is shadow IT with AI: unapproved tools, often fed company data.",
  "Reduce shadow AI with an approved alternative, a clear policy, discovery and training, not a ban alone.",
 ],
 "traps": [
  "Treating fairness as a launch checkbox. Bias can appear later as data changes, so audit on a schedule.",
  "Assuming open-weight models are free to use any way you like. Licenses can restrict use.",
 ],
 "tip": "When a scenario mentions screenshots going viral, think reputational loss. When it mentions a license or copied content, think IP risk.",
 "references": REFS,
 "sections": [],
 "examples": [
  {"title": "Illustrative scenario: the marketing team's secret tool",
   "scenario": "Marketing signs up for an AI writing tool with personal emails and uploads customer lists.",
   "takeaway": "Shadow AI. Offer an approved tool that meets the need, update the policy, and monitor for unapproved services."},
 ],
 "cases": [
  case("A recruiting model that learned bias (2018)",
   "Reuters reported that Amazon scrapped a resume-scoring tool trained mostly on men's resumes. It penalized resumes containing the word \"women's.\"",
   "Introduction of bias is a real risk; test outcomes across groups before and after launch.",
   "amazon", "Reuters via Euronews (Oct 10, 2018)"),
  case("Open weights, restricted use (2023)",
   "Meta's Llama 2 license required a separate license from Meta for products with more than 700 million monthly active users, and barred using outputs to improve other large language models.",
   "IP risk includes license terms, not just copyright. Legal review belongs before deployment.",
   "llamalic", "Meta: Llama 2 Community License"),
 ],
 "code": [code("c42_fairness.py", "Selection rates and the four-fifths rule",
               "Group B's rate is 60% of group A's, below the 0.8 rule of thumb, which suggests possible adverse impact worth investigating.")],
 "terms": [
  {"term": "Explainability", "definition": "Being able to understand why a model produced a particular outcome."},
  {"term": "Inclusiveness", "definition": "AI that serves and empowers all people, including those with disabilities."},
  {"term": "Shadow AI", "definition": "Use of AI tools or models outside approved channels."},
  {"term": "Autonomous system risk", "definition": "Harm from AI acting on its own beyond intended limits."},
 ],
 "check": [
  {"q": "Name Microsoft's six responsible AI principles.", "a": "Fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability."},
  {"q": "Staff paste code into a public chatbot. Which risk?", "a": "Accidental data leakage."},
  {"q": "What's the most effective response to shadow AI?", "a": "An approved alternative, a clear policy, discovery and training."},
 ],
 "sources": src("objectives", "msrai", "msrailearn", "oecd", "amazon", "samsung", "dpd", "zillow", "llamalic", "replit", "cfr1607", "sp80050"),
}

L["4.3"] = {
 "summary": "Know how the EU AI Act, OECD principles, ISO AI standards and the NIST AI RMF shape AI use, plus the corporate policies, vendor checks and data sovereignty rules that put them into practice.",
 "points": [
  "EU AI Act: prohibited practices (Article 5), high-risk systems with obligations, transparency duties (Article 50) and general-purpose AI model duties since August 2, 2025. As amended in 2026, Annex III high-risk duties apply from December 2, 2027.",
  "Top AI Act fines: up to €35 million or 7% of worldwide turnover for prohibited practices.",
  "OECD AI Principles: adopted 2019, updated 2024; five values-based principles and five recommendations.",
  "ISO/IEC 42001 sets certifiable AI management system requirements; ISO/IEC 23894 gives AI risk guidance for use with ISO 31000. The NIST AI RMF is voluntary, with Govern, Map, Measure and Manage.",
  "Corporate policies cover sanctioned vs. unsanctioned tools, private vs. public models, and sensitive data governance. Add third-party compliance evaluations and data sovereignty.",
 ],
 "traps": [
  "Using the original August 2, 2026 date for Annex III high-risk duties. The 2026 amendment moved it to December 2, 2027.",
  "Thinking the AI Act only applies to EU companies. Providers placing systems on the EU market are covered wherever they are.",
 ],
 "tip": "Certifiable management system: ISO/IEC 42001. Voluntary four-function framework: NIST AI RMF. Binding EU law with risk tiers: the AI Act.",
 "references": REFS,
 "sections": [
  {"title": "EU AI Act dates to know",
   "body": "As amended by Regulation (EU) 2026/1744:",
   "bullets": ["August 2, 2024: entered into force.", "February 2, 2025: prohibitions began to apply.",
               "August 2, 2025: general-purpose AI model obligations.", "December 2, 2027: Annex III high-risk obligations.",
               "August 2, 2028: high-risk AI in Annex I regulated products."]},
 ],
 "examples": [
  {"title": "Illustrative scenario: the US vendor with EU customers",
   "scenario": "A US company with no EU office sells an AI hiring tool to EU employers.",
   "takeaway": "The AI Act applies to providers placing systems on the EU market, and employment uses are high-risk."},
 ],
 "cases": [case("A €15 million privacy fine for a chatbot provider (2024)",
   "Italy's data protection authority fined OpenAI €15 million in December 2024 over issues including the legal basis for processing personal data to train ChatGPT.",
   "Data protection law already applies to AI training and services, alongside AI-specific rules.",
   "garante", "Lewis Silkin (Jan 14, 2025)")],
 "code": [code("c43_residency.py", "Check AI data flows against a residency policy",
               "EU customer data may only go to services running in allowed EU regions. A summarizer in a US region gets blocked.")],
 "terms": [
  {"term": "Prohibited AI practice", "definition": "An AI use banned outright under Article 5 of the EU AI Act, such as social scoring."},
  {"term": "General-purpose AI model", "definition": "A broadly capable model with its own obligations under the AI Act."},
  {"term": "Data sovereignty", "definition": "Data being subject to the laws of the place where it's stored or processed."},
  {"term": "Third-party compliance evaluation", "definition": "Assessing a vendor's controls with questionnaires, audits and certifications."},
  {"term": "Sanctioned tool", "definition": "An AI tool reviewed and approved for specific uses and data."},
 ],
 "check": [
  {"q": "What are the NIST AI RMF's four functions?", "a": "Govern, Map, Measure and Manage."},
  {"q": "Which ISO standard can an organization be certified against for AI management?", "a": "ISO/IEC 42001."},
  {"q": "Who must disclose a deepfake under Article 50(4)?", "a": "The deployer that publishes it."},
 ],
 "sources": src("objectives", "aiact", "art5", "art50", "oecd", "oecdupd", "iso42001", "iso23894", "iso23894ansi", "nistrmf", "nistcore", "nistrmfhome", "garante", "dnv"),
}
