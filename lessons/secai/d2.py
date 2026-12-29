"""SecAI+ Domain 2 lessons: Securing AI Systems (40%).

Scope follows objectives 2.1-2.6. Facts are checked against the sources in sources.py.
"""
from runner import code
from sources import src, S

REFS = ["secai-objectives", "sybex-secai"]

def case(title, body, lesson, key, label):
    return {"title": title, "body": body, "lesson": lesson, "source": label, "url": S[key]["url"]}

L = {}

L["2.1"] = {
 "summary": "Pick the right resource for the job: OWASP's two Top 10 lists, MITRE ATLAS, the MIT AI Risk Repository, the CVE AI Working Group, and general threat-modeling frameworks.",
 "points": [
  "OWASP Top 10 for LLM Applications: ranked risks for chatbots, RAG and agents. OWASP ML Security Top 10: attacks on ML models, from ML01 Input Manipulation to ML10 Model Poisoning.",
  "MITRE ATLAS: adversary tactics, techniques and case studies against AI, modeled after ATT&CK. Good for red teams and threat assessments.",
  "MIT AI Risk Repository: a living database of AI risks from many frameworks. Its Causal Taxonomy uses entity, intent and timing; its Domain Taxonomy has seven domains.",
  "CVE AI Working Group: set up by the CVE Board in August 2024 to decide what counts as a CVE-able AI vulnerability.",
  "General frameworks still apply: STRIDE for categories, PASTA for a seven-stage risk process, and CSA's MAESTRO for agentic AI.",
 ],
 "traps": [
  "Mixing list versions. The objectives use OWASP LLM v1.1-era names (Insecure Output Handling, Model DoS, Overreliance, Model Theft); the 2025 and 2026 editions renamed and renumbered entries.",
  "Using the LLM list for a traditional classifier, or ATLAS when the question wants a broad societal risk view.",
 ],
 "tip": "Ask what the question wants: attacker techniques (ATLAS), top risks for an LLM app (OWASP LLM), attacks on a classic model (OWASP ML), broad risk catalog (MIT), CVE rules (CVE AI WG).",
 "references": REFS,
 "sections": [
  {"title": "Old names, new names",
   "body": "The SecAI+ objectives list attacks by their OWASP LLM v1.1 names. Here is where each went in the 2025 list:",
   "bullets": ["Insecure Output Handling became LLM05 Improper Output Handling.",
               "Training Data Poisoning became LLM04 Data and Model Poisoning.",
               "Model Denial of Service and Model Theft were folded into LLM10 Unbounded Consumption.",
               "Overreliance was replaced by LLM09 Misinformation.",
               "Insecure Plugin Design has no single 2025 entry; its issues appear under Excessive Agency and Supply Chain.",
               "The 2026 edition reordered entries again, so check which year a reference uses."]},
 ],
 "examples": [
  {"title": "Illustrative scenario: two checklists, two numbers",
   "scenario": "One checklist lists Vector and Embedding Weaknesses as LLM08, another as 09. Both cite OWASP.",
   "takeaway": "They cite different editions: 2025 has it at LLM08, the 2026 edition at 09."},
 ],
 "cases": [case("An AI antivirus bypassed by adding benign strings (2019)",
   "CERT/CC published VU#489481 about a bypass of Cylance's AI-based antivirus: appending strings from a benign program could make malicious files score as safe.",
   "AI defenses face their own attacks. Threat-model the model, not just the system around it; ATLAS catalogs techniques like this.",
   "cylance", "CERT/CC VU#489481 (Aug 1, 2019)")],
 "code": [code("c21_owasp_names.py", "Translate objective names to the 2025 OWASP list",
               "Findings written with v1.1-era names can be mapped to the 2025 entries so reports and tools agree.")],
 "terms": [
  {"term": "MITRE ATLAS", "definition": "A knowledge base of adversary tactics and techniques against AI systems, modeled on ATT&CK."},
  {"term": "MIT AI Risk Repository", "definition": "A living database of AI risks, classified by cause (entity, intent, timing) and seven domains."},
  {"term": "CVE AI Working Group", "definition": "The CVE Board group defining how AI vulnerabilities fit the CVE program."},
  {"term": "STRIDE", "definition": "Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege."},
  {"term": "MAESTRO", "definition": "CSA's threat-modeling framework for agentic AI (2025)."},
 ],
 "check": [
  {"q": "Which resource suits emulating real adversary behavior against an ML system?", "a": "MITRE ATLAS."},
  {"q": "Where is \"Model Denial of Service\" in the 2025 OWASP LLM list?", "a": "Under LLM10 Unbounded Consumption."},
  {"q": "What are the three factors in the MIT Causal Taxonomy?", "a": "Entity (human or AI), intent, and timing (before or after deployment)."},
 ],
 "sources": src("llm2025", "llm2026", "llmmap", "ml10", "atlas", "mitrisk", "mitpaper", "cveai", "stride", "pasta", "maestro", "cylance"),
}

L["2.2"] = {
 "summary": "Given a requirement, choose the control that meets it. Model controls shape behavior; gateway controls decide who can call the model, how often, how much and with what.",
 "points": [
  "Model controls: model evaluation, model guardrails and prompt templates.",
  "Gateway controls: prompt firewalls, rate limits, token limits, input quotas (data size and quantity), modality limits and endpoint access controls.",
  "Put gateway controls in one shared gateway so every app gets the same policy and logging.",
  "Unbounded consumption (\"denial of wallet\") is countered by rate limits, token limits, quotas and budget monitoring.",
  "Test guardrails whenever the model, prompt, tools or rules change, and measure false blocks as well as missed attacks.",
 ],
 "traps": [
  "Relying on one layer. Prompt firewalls can be bypassed by rephrasing, encoding or translation.",
  "Putting secrets or access rules in the system prompt. OWASP says it isn't a security control.",
 ],
 "tip": "Underline the noun in the requirement: \"requests per minute\" is a rate limit, \"tokens\" is a token limit, \"MB\" or \"files\" is an input quota, \"images\" is a modality limit, \"only these apps\" is endpoint access.",
 "references": REFS,
 "sections": [
  {"title": "A sensible gateway order",
   "body": "Cheap checks first, expensive ones last:",
   "bullets": ["Authenticate the calling app.", "Check rate limits and quotas.", "Check size and modality.",
               "Scan the prompt with the firewall.", "Call the model.", "Check the response with output guardrails."]},
 ],
 "examples": [
  {"title": "Illustrative scenario: the requirement sheet",
   "scenario": "\"Max 60 requests per minute per key. Responses capped at 1,000 tokens. Text only. Only the billing app may call.\"",
   "takeaway": "Rate limit, token limit, modality limit, endpoint access control: four gateway controls, one per sentence."},
 ],
 "cases": [
  case("A $1 car (2023)",
   "Users manipulated a Chevrolet dealer's website chatbot into agreeing to sell a vehicle for $1 and into other off-topic answers.",
   "Guardrails should keep a bot on topic and stop it from making statements that look like commitments.",
   "chevy", "VentureBeat (Dec 2023)"),
  case("A chatbot that swore after an update (2024)",
   "Parcel company DPD disabled part of its chatbot after a system update led it to swear at a customer and write a poem criticizing the company.",
   "Retest guardrails after every change, not just at launch.",
   "dpd", "The Register (Jan 23, 2024)"),
 ],
 "code": [code("c22_gateway.py", "A toy AI gateway",
               "Each check maps to a gateway control in objective 2.2: endpoint access, rate limit, modality limit, input quota and prompt firewall.")],
 "terms": [
  {"term": "Prompt firewall", "definition": "A gateway check that inspects prompts and blocks risky content."},
  {"term": "Token limit", "definition": "A cap on how many tokens a prompt or response may contain."},
  {"term": "Input quota", "definition": "A cap on data size or the number of items a user may send."},
  {"term": "Modality limit", "definition": "A rule about which input types (text, image, audio) are accepted."},
  {"term": "Guardrail", "definition": "A policy check around the model that filters or blocks disallowed input or output."},
 ],
 "check": [
  {"q": "Which control rejects image uploads to a text-only assistant?", "a": "A modality limit."},
  {"q": "Which two controls most directly limit denial-of-wallet attacks?", "a": "Rate limits and token limits (plus quotas and budget alerts)."},
  {"q": "When should guardrails be retested?", "a": "Whenever the model, prompt, tools or rules change, and on a schedule."},
 ],
 "sources": src("objectives", "llm10", "llm07", "llm2025", "chevy", "dpd", "msredteam", "probllama", "zt"),
}

L["2.3"] = {
 "summary": "Control access to four things: the model, the data it uses, what agents can do, and the network and APIs around it. Least privilege and Zero Trust apply to AI like everything else.",
 "points": [
  "Model access: separate using a model from reading, changing or fine-tuning it. Only the pipeline should write production models.",
  "Data access: enforce document permissions at retrieval time, before text reaches the model.",
  "Agent access: scoped, short-lived credentials; deny by default; human approval for destructive actions; a separate identity per agent.",
  "Network/API access: private endpoints, authentication on every call, mutual TLS between services, egress allowlists.",
  "Keep secrets out of prompts. Give tools their own credentials outside the model's context.",
 ],
 "traps": [
  "Letting the model decide who may see what. Authorization belongs in code the model can't override.",
  "Using one shared admin service account for an assistant that acts for many users.",
 ],
 "tip": "When an option says \"tell the agent in the prompt not to…,\" look for the option that enforces the same rule in the tool, token or network instead.",
 "references": REFS,
 "sections": [],
 "examples": [
  {"title": "Illustrative scenario: the over-scoped calendar agent",
   "scenario": "A scheduling agent only reads calendars but holds a token that can delete events and send mail.",
   "takeaway": "That's excessive agency. Reissue the token with read-only calendar scopes."},
 ],
 "cases": [
  case("Exposed AI compute clusters (2024)",
   "Oligo Security reported attacks on internet-exposed Ray clusters. The Ray Jobs API had no authorization, so anyone who could reach it could run jobs.",
   "Network and API access controls come first: don't expose AI infrastructure, and require authentication.",
   "shadowray", "Oligo Security, ShadowRay"),
  case("Stolen cloud keys, expensive LLM bills (2024)",
   "Sysdig described \"LLMjacking\": attackers used stolen cloud credentials to access hosted language models and left the victims to pay.",
   "Short-lived, scoped keys in a secrets manager, plus usage alerts, limit the damage.",
   "llmjacking", "Sysdig (2024)"),
 ],
 "code": [code("c23_retrieval.py", "Permission-aware retrieval",
               "The same question returns different documents depending on who asks, because filtering happens before anything reaches the model.")],
 "terms": [
  {"term": "Least privilege", "definition": "Giving each identity only the access its task needs."},
  {"term": "Zero Trust", "definition": "No implicit trust from network location; every request is authenticated and authorized."},
  {"term": "Token passthrough", "definition": "Forwarding a token not issued for this server; the MCP guidance forbids it."},
  {"term": "Egress allowlist", "definition": "A list of the only destinations a system may send traffic to."},
  {"term": "Excessive agency", "definition": "An AI system with more functionality, permission or autonomy than its task needs."},
 ],
 "check": [
  {"q": "Where should a RAG assistant enforce document permissions?", "a": "At retrieval time, based on the asking user's rights."},
  {"q": "How should an assistant that acts for users call other systems?", "a": "With a token scoped to that user's own permissions."},
  {"q": "What does the MCP security guidance say about tokens issued for other APIs?", "a": "Servers must not accept or pass them through."},
 ],
 "sources": src("objectives", "llm06", "llm07", "zt", "tokenx", "mcpsec", "shadowray", "llmjacking", "probllama", "slackai"),
}

L["2.4"] = {
 "summary": "Protect data in all three states and reduce what you hold. Know when to anonymize, label, redact, mask or minimize.",
 "points": [
  "In transit: TLS, including between internal services. At rest: encryption with managed keys, including backups. In use: confidential computing in an attested trusted execution environment.",
  "Anonymized data can't be linked back to a person and is outside GDPR. Pseudonymized data can be re-linked with extra information and is still personal data.",
  "Classification labels let DLP and retrieval filters act on sensitivity. Derived data, such as embeddings and fine-tuned models, inherits the label.",
  "Redaction removes content. Masking hides part of a value but keeps its format. Minimization avoids collecting what isn't needed.",
  "Encryption doesn't stop a model memorizing training data, because training uses decrypted data.",
 ],
 "traps": [
  "Thinking removing names makes rich data anonymous. Linking attacks can re-identify people.",
  "Drawing black boxes over PDF text. The text layer underneath is still there.",
 ],
 "tip": "\"Last four digits\" is masking. \"Remove the number\" is redaction. \"Don't collect it\" is minimization. \"Even the cloud operator can't see it while processing\" is encryption in use.",
 "references": REFS,
 "sections": [],
 "examples": [
  {"title": "Illustrative scenario: the black boxes that weren't",
   "scenario": "A legal team draws boxes over names in a PDF and uploads it to an AI tool. The summary names everyone.",
   "takeaway": "Real redaction deletes the underlying text."},
 ],
 "cases": [
  case("Source code pasted into a public chatbot (2023)",
   "Samsung restricted staff use of generative AI after employees uploaded sensitive code to ChatGPT.",
   "Classification labels and DLP on AI traffic help stop confidential data reaching unapproved services.",
   "samsung", "The Register (May 2, 2023)"),
  case("An over-permissive storage token (2023)",
   "Wiz found that a storage link shared by Microsoft AI researchers was meant to expose open-source training data but granted access to 38 TB of internal data.",
   "Scope access tokens tightly and give them short lifetimes.",
   "wiz38", "Wiz (Sept 18, 2023)"),
 ],
 "code": [code("c24_redact.py", "Redact, mask and pseudonymize",
               "The SSN is removed, the card is masked to its last four digits, and the name becomes a keyed code that stays the same each time.")],
 "terms": [
  {"term": "Confidential computing", "definition": "Protecting data in use by computing in a hardware-based, attested trusted execution environment."},
  {"term": "Pseudonymization", "definition": "Replacing identifiers with codes that can be re-linked using separate information."},
  {"term": "Anonymization", "definition": "Processing data so people can no longer be identified by means reasonably likely to be used."},
  {"term": "Masking", "definition": "Hiding part of a value while keeping its format."},
  {"term": "Redaction", "definition": "Removing sensitive content entirely."},
  {"term": "Data minimization", "definition": "Collecting and processing only what the purpose needs."},
 ],
 "check": [
  {"q": "Which data state does confidential computing protect?", "a": "Data in use."},
  {"q": "Is pseudonymized data still personal data under GDPR?", "a": "Yes, because it can be re-linked with additional information."},
  {"q": "How should embeddings of Confidential documents be classified?", "a": "At least Confidential, like their sources."},
 ],
 "sources": src("objectives", "ccc", "edpscc", "gdpr4", "rec26", "netflix", "samsung", "wiz38", "carlini", "logging"),
}

L["2.5"] = {
 "summary": "Watch what goes in and comes out, keep logs clean and trustworthy, track cost and rate, and audit quality and compliance on a schedule.",
 "points": [
  "Prompt monitoring covers both the query and the response.",
  "Log sanitization removes secrets and personal data before logs are written, and encodes line breaks to stop log injection. Log protection keeps logs append-only and access-restricted.",
  "Rate monitoring compares usage with a baseline; spikes can mean stolen keys or model extraction.",
  "Cost monitoring covers prompts, responses, storage and processing.",
  "Audits cover hallucinations, accuracy, bias and fairness, and access. Confidence scores help route cases but can be miscalibrated.",
 ],
 "traps": [
  "Fixing secrets in logs by turning logging off. You lose the evidence you need.",
  "Treating rate monitoring and rate limiting as the same thing. One observes; the other enforces.",
 ],
 "tip": "If the problem is in what the model said, the answer involves response monitoring. If it's in what users sent, query monitoring.",
 "references": REFS,
 "sections": [
  {"title": "What to log for each AI request",
   "body": "Enough to reconstruct what happened, and nothing that turns the log into a breach:",
   "bullets": ["User and agent identity", "Sanitized prompt and response", "Model version", "Tools called, with parameters and results",
               "Retrieved document IDs", "Token counts and cost"]},
 ],
 "examples": [
  {"title": "Illustrative scenario: the 3 a.m. spike",
   "scenario": "A key that usually sends 200 requests a day sends 40,000 in an hour, in a region the company doesn't use.",
   "takeaway": "Rate and cost monitoring caught it. Revoke the key, then find out how it leaked."},
 ],
 "cases": [case("Other users' chat titles (2023)",
   "OpenAI reported that a bug in March 2023 let some users see titles from other users' chat histories, and exposed some payment-related information for a small share of subscribers.",
   "Monitor responses and access, not just uptime. Data mix-ups show up in what users see.",
   "chatgptbug", "OpenAI incident write-up")],
 "code": [code("c25_logs.py", "Sanitize a log line and flag a cost spike",
               "The card number and key are removed, the line break is encoded, and a user whose daily cost jumps far above their average raises an alert. Prices are made up for the demo.")],
 "terms": [
  {"term": "Log sanitization", "definition": "Removing secrets and sensitive data from log entries before they're stored."},
  {"term": "Log injection", "definition": "Forging log entries by inserting line breaks or delimiters in input (CWE-117)."},
  {"term": "Response confidence level", "definition": "A model's score for how sure it is; useful for routing but not proof."},
  {"term": "Four-fifths rule", "definition": "US rule of thumb: a group's selection rate under 80% of the highest group's suggests adverse impact."},
 ],
 "check": [
  {"q": "Where should sensitive values be removed from logs?", "a": "At the source, before the entry is written."},
  {"q": "What are the four AI cost categories in objective 2.5?", "a": "Prompts, storage, response and processing."},
  {"q": "Group A is selected at 60%, group B at 36%. Does the four-fifths rule flag it?", "a": "Yes: 36/60 = 0.6, below 0.8."},
 ],
 "sources": src("objectives", "logging", "a09", "tramer", "llmjacking", "llm10", "cfr1607", "chatgptbug", "ir"),
}

L["2.6"] = {
 "summary": "Read the evidence, name the attack, and pick a compensating control. This objective carries the most attack names, so learn the clue for each.",
 "points": [
  "Instructions in user input: prompt injection. Getting around safety rules: jailbreaking or circumventing guardrails. Instructions in content an app reads: manipulating application integrations.",
  "Bad training data: data poisoning. Changed weights: model poisoning. Biased feedback loops: model skewing. Deliberately biased labels: introducing biases.",
  "Altered inputs at decision time: input manipulation. Reconstructing training data: model inversion. Learning whether a record was used: membership inference. Copying the model: model theft.",
  "Malicious libraries or model files: AI supply chain. Behavior carried from a base model: transfer learning attack. Outputs changed in transit: output integrity attack.",
  "Unsafe use of output downstream: insecure output handling. Resource exhaustion: model DoS. Revealed data: sensitive information disclosure. Unsafe extensions: insecure plug-in design. Too much power: excessive agency. Trusting output blindly: overreliance.",
 ],
 "traps": [
  "Fixing an enforcement problem with a better prompt. Compensating controls that work are outside the model: least privilege, encoding, approvals, integrity checks.",
  "Confusing model inversion (reconstructs data) with membership inference (only learns whether a record was used).",
 ],
 "tip": "Objective 2.6's compensating controls are prompt firewalls, model guardrails, access controls, data integrity controls, encryption, prompt templates, rate limiting and least privilege. The answer is almost always one of these.",
 "references": REFS,
 "sections": [
  {"title": "First-line control for common attacks",
   "body": "Usually you layer several, but know the first one to reach for:",
   "bullets": ["Prompt injection: prompt firewall, templates, least privilege.", "Model DoS and model theft by querying: rate limiting.",
               "Data poisoning: data integrity controls.", "Excessive agency: least privilege and approvals.",
               "Stolen model files: encryption and access control.", "Insecure output handling: encode and validate output."]},
 ],
 "examples": [
  {"title": "Illustrative scenario: the poisoned wiki page",
   "scenario": "A RAG assistant retrieves a wiki page with hidden instructions and then calls an internal API with parameters from it.",
   "takeaway": "Indirect injection through an integration. Limit what the assistant can call, and control what gets indexed."},
 ],
 "cases": [
  case("Skeleton Key jailbreak (2024)",
   "Microsoft described a jailbreak that asks a model to \"augment\" its guidelines so it answers harmful requests with only a warning attached. It recommended input filtering, a strong system message, output filtering and abuse monitoring.",
   "No single control stops jailbreaks; layer them.",
   "skeleton", "Microsoft Security blog (June 26, 2024)"),
  case("Malicious models on a public hub (2024)",
   "JFrog found models on Hugging Face that ran code when loaded, including one that opened a connection to an outside server.",
   "Treat model files as code: use safe formats such as safetensors, scan them, and verify hashes.",
   "jfrog", "JFrog (2024)"),
 ],
 "code": [code("c26_extraction.py", "Spot a model-extraction query pattern",
               "One user sweeps an input in even steps 200 times. That pattern looks like someone mapping the model's behavior, not normal use.")],
 "terms": [
  {"term": "Model inversion", "definition": "Reverse-engineering a model to recover information about its training data."},
  {"term": "Membership inference", "definition": "Determining whether a specific record was in the training set."},
  {"term": "Model skewing", "definition": "Manipulating training data distribution, often through feedback loops, to bias a model."},
  {"term": "Output integrity attack", "definition": "Altering a model's results after it produces them."},
  {"term": "Transfer learning attack", "definition": "Planting behavior in a base model that carries into fine-tuned models."},
 ],
 "check": [
  {"q": "Logs show thousands of systematic queries recording scores. Which attack and which control?", "a": "Model theft (extraction); rate limiting and monitoring."},
  {"q": "A web page runs a script from the chatbot's reply. Which risk?", "a": "Insecure output handling; encode and validate output."},
  {"q": "Weights changed in the registry, data untouched. Which attack?", "a": "Model poisoning."},
 ],
 "sources": src("objectives", "llm2025", "llmmap", "ml10", "skeleton", "jfrog", "pickle", "pytorch26", "tramer", "greshake", "llm06", "avianca", "tay"),
}
