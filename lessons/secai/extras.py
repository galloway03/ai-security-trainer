"""SecAI+ flashcards, trap patterns and 11th hour cram sheet. CompTIA SecAI+ content only."""
from sources import src

# ---- flashcards: (objective, front, back)
_CARDS = [
 ("1.1", "Labels / no labels / rewards", "Supervised / unsupervised / reinforcement learning."),
 ("1.1", "Quantization vs pruning", "Quantization lowers each weight's precision (e.g., int8). Pruning removes low-value weights."),
 ("1.1", "Epoch", "One full pass over the entire training set."),
 ("1.1", "Zero-, one-, multi-shot", "Zero, one or several worked examples in the prompt."),
 ("1.1", "GAN", "A generator makes data; a discriminator judges whether it's real."),
 ("1.2", "Provenance vs lineage", "Provenance: where data came from. Lineage: how it moved and changed."),
 ("1.2", "Integrity check for a dataset", "Compare cryptographic hashes or signatures with the source's values."),
 ("1.2", "RAG", "Retrieve relevant documents at question time and add them to the prompt; update the index, not the model."),
 ("1.2", "Watermarking limits", "Marks can be removed. Pair with provenance metadata and detection."),
 ("1.3", "In the loop / oversight / validation", "Approves before action / supervises and can stop / checks output is correct."),
 ("1.3", "Drift caught by", "Monitoring and maintenance."),
 ("1.3", "Automation bias", "Over-relying on AI output; named in EU AI Act Article 14."),
 ("2.1", "ATLAS", "Adversary tactics and techniques against AI, modeled on ATT&CK, with case studies."),
 ("2.1", "MIT AI Risk Repository", "Living database of AI risks; Causal Taxonomy (entity, intent, timing) and seven domains."),
 ("2.1", "CVE AI Working Group", "Created by the CVE Board in August 2024 to define CVE-able AI vulnerabilities."),
 ("2.1", "v1.1 names in 2025 list", "Insecure Output Handling → LLM05 Improper Output Handling. Model DoS and Model Theft → LLM10 Unbounded Consumption. Overreliance → LLM09 Misinformation."),
 ("2.2", "Model controls", "Model evaluation, model guardrails, prompt templates."),
 ("2.2", "Gateway controls", "Prompt firewall, rate limit, token limit, input quotas (size, quantity), modality limit, endpoint access control."),
 ("2.2", "Denial of wallet", "Unbounded consumption that runs up costs. Rate limits, token limits, quotas, budget alerts."),
 ("2.3", "Four access areas", "Model, data, agent, network/API."),
 ("2.3", "Agent acting for a user", "Use a token scoped to that user's permissions, not a shared admin account."),
 ("2.3", "MCP token passthrough", "Forbidden: servers must not accept tokens not issued for them."),
 ("2.4", "Encryption in use", "Confidential computing: a hardware-based, attested trusted execution environment."),
 ("2.4", "Pseudonymized data", "Still personal data under GDPR, because it can be re-linked."),
 ("2.4", "Mask vs redact vs minimize", "Hide part / remove / don't collect."),
 ("2.5", "AI cost categories", "Prompts, storage, response, processing."),
 ("2.5", "Log sanitization", "Remove secrets and personal data, and encode line breaks, before writing logs."),
 ("2.5", "Four-fifths rule", "A group's selection rate under 80% of the highest group's suggests adverse impact (29 CFR 1607.4)."),
 ("2.6", "Inversion vs membership inference", "Inversion reconstructs training data; membership inference learns whether a record was used."),
 ("2.6", "Data vs model poisoning", "Data poisoning corrupts training data; model poisoning changes the weights."),
 ("2.6", "Model skewing", "Biasing the model through manipulated feedback or data distribution."),
 ("2.6", "Insecure output handling fix", "Encode and validate output before it reaches browsers or interpreters."),
 ("3.1", "Anomaly vs signature", "Anomaly: deviation from baseline, catches new attacks. Signature: known pattern."),
 ("3.1", "MCP server", "Exposes tools, resources and prompts to AI applications through a standard protocol."),
 ("3.1", "AI pen testing prerequisite", "Written authorization, defined scope and limits."),
 ("3.2", "Misinformation vs disinformation", "False without intent to harm / deliberately misleading (CISA)."),
 ("3.2", "Deepfake payment request", "Verify through a separate channel you already know; use two-person approval."),
 ("3.2", "AI and phishing tells", "AI removes spelling and grammar errors; use phishing-resistant MFA."),
 ("3.3", "Code scanning vs SCA", "Your own code / third-party components."),
 ("3.3", "Regression test for AI", "Rerun past attack prompts so fixed jailbreaks stay fixed."),
 ("3.3", "No-code vs low-code", "Visual only / visual plus small scripts."),
 ("4.1", "AI Center of Excellence", "Central team that sets standards, shares expertise and reviews use cases."),
 ("4.1", "Independent assessment", "AI auditor who didn't build the system."),
 ("4.1", "MLOps engineer", "Automates model deployment, monitoring and retraining."),
 ("4.2", "Microsoft's six principles", "Fairness; reliability and safety; privacy and security; inclusiveness; transparency; accountability."),
 ("4.2", "Shadow AI", "Unapproved AI tools; reduce with an approved alternative, policy, discovery and training."),
 ("4.2", "Transparency vs explainability", "Openness about the system / understanding why it gave a result."),
 ("4.3", "EU AI Act Annex III date", "December 2, 2027, as amended in 2026 (older materials say August 2, 2026)."),
 ("4.3", "EU AI Act top fine", "Up to €35M or 7% of worldwide turnover for prohibited practices."),
 ("4.3", "NIST AI RMF functions", "Govern, Map, Measure, Manage. Voluntary."),
 ("4.3", "ISO/IEC 42001 vs 23894", "Certifiable AI management system / AI risk guidance used with ISO 31000."),
 ("4.3", "OECD AI Principles", "Adopted 2019, updated 2024: five values-based principles, five recommendations."),
]
_n = {}
FLASHCARDS = []
for sub, front, back in _CARDS:
    _n[sub] = _n.get(sub, 0) + 1
    FLASHCARDS.append({"id": f"sf{sub}-{_n[sub]:03d}", "subdomain": sub, "front": front, "back": back})

# ---- trap patterns (study advice; facts cite sources)
TRAPS = [
 {"id": "st01", "title": "The prompt isn't enforcement",
  "body": "When a rule must always hold, options that only reword the system prompt are weaker than controls in code, tokens or the network. OWASP says system prompts shouldn't be relied on as security controls.",
  "example": "\"Tell the agent never to delete records\" versus \"remove the delete permission from its token.\"",
  "sources": src("llm07", "llm06")},
 {"id": "st02", "title": "Old names, new lists",
  "body": "The objectives use OWASP LLM v1.1-era names. The 2025 and 2026 lists renamed and renumbered entries. Answer with the name the question uses.",
  "example": "\"Model denial of service\" in a question; \"LLM10 Unbounded Consumption\" in the 2025 list.",
  "sources": src("llmmap", "llm2026")},
 {"id": "st03", "title": "Integrity is not confidentiality",
  "body": "Hashes and signatures detect changes. Encryption keeps data secret but doesn't show whether it was altered before you got it.",
  "example": "\"Prove the training files weren't tampered with\" → compare hashes, not \"encrypt the files.\"",
  "sources": src("poison")},
 {"id": "st04", "title": "Similar attack names",
  "body": "Inversion reconstructs training data; membership inference only learns whether a record was used. Data poisoning changes training data; model poisoning changes weights; skewing works through feedback.",
  "example": "\"Was this patient in the training set?\" is membership inference, not inversion.",
  "sources": src("ml10")},
 {"id": "st05", "title": "Read the requirement's noun",
  "body": "Gateway questions hinge on what is being limited: requests over time, tokens, megabytes or files, input type, or who may call.",
  "example": "\"No more than 20 documents a day\" is an input quota on quantity, not a rate limit."},
 {"id": "st06", "title": "Process beats detection for deepfakes",
  "body": "Spotting fakes gets harder as tools improve. Options that verify through a separate, known channel beat options that rely on noticing flaws. The FBI recommends hanging up and calling back.",
  "example": "\"Call back on the number in the vendor file\" beats \"look for blurry edges in the video.\"",
  "sources": src("ic3", "arup")},
 {"id": "st07", "title": "Pseudonymized isn't anonymous",
  "body": "If data can be re-linked with extra information, it's still personal data under GDPR.",
  "example": "Names replaced by CUST-1042 with a lookup table kept elsewhere: pseudonymized, still in scope.",
  "sources": src("gdpr4", "rec26")},
 {"id": "st08", "title": "Humans in name only",
  "body": "A review step where people approve almost everything isn't a control. Look for answers that audit approvals, measure overrides or route by risk.",
  "example": "A 99% approval rate on AI-recommended closures points to automation bias.",
  "sources": src("art14")},
 {"id": "st09", "title": "Match the framework to the job",
  "body": "ATLAS for attacker techniques, OWASP LLM for LLM app risks, OWASP ML for classic model attacks, MIT for a broad risk catalog, CVE AI WG for CVE scope. ISO/IEC 42001 for certification, NIST AI RMF for voluntary risk management.",
  "example": "\"Emulate adversary behavior against our fraud model\" → MITRE ATLAS.",
  "sources": src("atlas", "mitrisk", "cveai", "iso42001", "nistrmf")},
 {"id": "st10", "title": "Dates that moved",
  "body": "The EU AI Act was amended in 2026. Annex III high-risk duties now apply from December 2, 2027, not August 2, 2026.",
  "example": "An option saying \"August 2, 2026\" for Annex III is the old date.",
  "sources": src("aiact")},
]

CRAM_INTRO = "One page to read before the exam. Facts cite the source they were checked against; anything without a source is study advice."

def _i(term, text, *keys):
    item = {"term": term, "text": text}
    if keys: item["sources"] = src(*keys)
    return item

CRAM_SECTIONS = [
 {"title": "D1 Basic AI concepts (17%)", "domain": "D1", "items": [
  _i("Learning types", "Labels: supervised. No labels: unsupervised. Rewards: reinforcement.", "gml"),
  _i("Shrinking models", "Quantization lowers precision (int8 ≈ 4x smaller). Pruning removes weights.", "quant", "prune"),
  _i("Prompts", "Zero/one/multi-shot = number of examples. System prompt = standing instructions, not security.", "fewshot", "llm07"),
  _i("Data words", "Provenance: origin. Lineage: path and changes. Integrity: unchanged. Augmentation adds; balancing evens out."),
  _i("RAG", "Retrieve at question time; embeddings in a vector store; enforce permissions at retrieval.", "rag", "llm2025"),
  _i("People", "In the loop approves; oversight can stop; validation checks correctness. Watch automation bias.", "art14"),
 ]},
 {"title": "D2 Securing AI systems (40%)", "domain": "D2", "items": [
  _i("Resources", "ATLAS: techniques. OWASP LLM / ML: top risks. MIT: risk catalog (entity, intent, timing; 7 domains). CVE AI WG: CVE scope.", "atlas", "mitpaper", "cveai"),
  _i("OWASP renames", "Insecure Output Handling → Improper Output Handling. Model DoS and Model Theft → Unbounded Consumption. Overreliance → Misinformation.", "llmmap"),
  _i("Gateway", "Auth → rate/quota → size/modality → prompt firewall → model → output guardrail.", "llm10"),
  _i("Access", "Model, data, agent, network/API. Scoped tokens, deny by default, approvals for destructive actions.", "llm06", "zt"),
  _i("Data states", "Transit: TLS. Rest: encryption + managed keys. Use: confidential computing.", "ccc"),
  _i("Monitoring", "Queries and responses; sanitize and protect logs; rate and cost; audit hallucinations, accuracy, bias, access.", "logging"),
  _i("Attack clues", "Inversion rebuilds data; membership inference asks \"was it used?\"; skewing via feedback; model theft via systematic queries.", "ml10", "tramer"),
 ]},
 {"title": "D3 AI-assisted security (24%)", "domain": "D3", "items": [
  _i("Tools", "IDE, browser and CLI plug-ins; chatbots; personal assistants; MCP servers. Limit what they read and confirm what they run.", "mcpserver"),
  _i("Detection", "Signatures for known; anomaly detection for new; pattern recognition for campaigns."),
  _i("Deepfakes", "Verify through a known channel; two-person approval. Arup lost about US$25M to a deepfake video call.", "arup", "ic3"),
  _i("Terms", "Misinformation: no intent. Disinformation: deliberate.", "cisamdm"),
  _i("CI/CD", "Code scanning (own code), SCA (third-party), unit, regression, model tests, automated rollback.", "ssdfai", "cdx"),
 ]},
 {"title": "D4 Governance, risk and compliance (19%)", "domain": "D4", "items": [
  _i("Structures", "AI Center of Excellence; AI policies and procedures; named owners; independent auditors."),
  _i("Principles", "Microsoft's six: fairness, reliability and safety, privacy and security, inclusiveness, transparency, accountability.", "msrai"),
  _i("Risks", "Bias, data leakage, reputational loss, accuracy and performance, IP, autonomous systems; shadow AI.", "objectives"),
  _i("EU AI Act", "Bans (Art. 5); transparency (Art. 50); GPAI duties since Aug 2, 2025; Annex III from Dec 2, 2027; top fine €35M or 7%.", "aiact", "art5", "art50"),
  _i("Frameworks", "NIST AI RMF: voluntary; Govern, Map, Measure, Manage. ISO/IEC 42001: certifiable. ISO/IEC 23894: risk guidance. OECD: 5 principles, updated 2024.", "nistrmf", "iso42001", "iso23894", "oecdupd"),
 ]},
]

CRAM_REMINDERS = [
 "Read every option before answering; several may sound right.",
 "Watch qualifiers: BEST, MOST, FIRST.",
 "Prefer controls enforced outside the model over prompt wording.",
 "For performance-based items, flag them and come back if they eat time.",
 "Up to 60 questions in 60 minutes; pass mark 600 on a 100–900 scale.",
]
