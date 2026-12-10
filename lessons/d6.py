"""Domain 6 lesson enrichment. Code snippets are read from lessons/code and were executed to capture output.

Every factual claim names its source in parentheses, and each source below was opened and checked.
Worked examples are made up for teaching and are titled "Illustrative scenario".
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from d1 import code  # same runner: executes the snippet and stores its real output

SRC = {
    "maestro": {"title": "Cloud Security Alliance: Agentic AI Threat Modeling Framework: MAESTRO (Feb 6, 2025)", "url": "https://cloudsecurityalliance.org/articles/agentic-ai-threat-modeling-framework-maestro"},
    "atlas": {"title": "MITRE ATLAS Fact Sheet", "url": "https://atlas.mitre.org/pdf-files/MITRE_ATLAS_Fact_Sheet.pdf"},
    "cylance": {"title": "CERT/CC Vulnerability Note VU#489481: Cylance Antivirus bypass (Aug 1, 2019)", "url": "https://kb.cert.org/vuls/id/489481/"},
    "sp800218a": {"title": "NIST SP 800-218A: Secure Software Development Practices for Generative AI and Dual-Use Foundation Models (July 2024)", "url": "https://csrc.nist.gov/pubs/sp/800/218/a/final"},
    "openai_outage": {"title": "OpenAI status page: incident write-up (Dec 11, 2024)", "url": "https://status.openai.com/incidents/ctrsv3lwd797/write-up"},
    "llama2": {"title": "Meta: Llama 2 Community License Agreement (July 18, 2023)", "url": "https://ai.meta.com/llama/license/"},
    "msredteam": {"title": "Bullwinkel et al. (Microsoft AI Red Team), Lessons From Red Teaming 100 Generative AI Products (arXiv 2501.07238, 2025)", "url": "https://arxiv.org/abs/2501.07238"},
    "skeleton": {"title": "Microsoft Security: Mitigating Skeleton Key, a new type of generative AI jailbreak technique (June 26, 2024)", "url": "https://microsoft.com/en-us/security/blog/2024/06/26/mitigating-skeleton-key-a-new-type-of-generative-ai-jailbreak-technique"},
    "madry": {"title": "Madry et al., Towards Deep Learning Models Resistant to Adversarial Attacks (arXiv 1706.06083)", "url": "https://arxiv.org/abs/1706.06083v4"},
    "classifier": {"title": "OpenAI: New AI classifier for indicating AI-written text (updated July 20, 2023)", "url": "https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/"},
}

L = {}

L["6.1"] = {
 "sections": [
  {"title": "Pick a method that fits", "body":
   "STRIDE sorts threats into six types: spoofing, tampering, repudiation, information disclosure, denial of service and elevation of privilege. PASTA is a risk-centric method tied to business impact. MAESTRO (Multi-Agent Environment, Security, Threat, Risk, and Outcome) was published by the Cloud Security Alliance in February 2025 for agentic AI (CSA, 2025).\n\n"
   "The CSA article argues that STRIDE gives useful baseline categories but doesn't cover AI-specific threats such as adversarial ML or data poisoning, or multiple interacting agents. MAESTRO uses a seven-layer reference architecture: foundation models, data operations, agent frameworks, deployment and infrastructure, evaluation and observability, security and compliance, and the agent ecosystem. It also looks for threats that cross layers, such as supply chain attacks, lateral movement and privilege escalation (CSA, 2025)."},
  {"title": "Actors and attack types", "body":
   "Threat actors include outside attackers, insiders and compromised non-human agents with valid credentials. Adversarial ML attacks include evasion, poisoning, model extraction, model inversion, backdoors and membership inference. GenAI, RAG, agentic and multimodal systems add more, such as instructions hidden in retrieved documents or images, and attacks that exhaust compute or tokens."},
  {"title": "Use shared knowledge", "body":
   "MITRE ATLAS is \"a globally accessible, living knowledge base of adversary tactics and techniques\" based on \"real-world attack observations and realistic demonstrations\", and is modeled after MITRE ATT&CK (MITRE ATLAS fact sheet). Use it to check your threat model against attacks that have actually happened."},
 ],
 "examples": [
  {"title": "Illustrative scenario: Which method?",
   "scenario": "A team is threat modeling a system where a planner agent hands tasks to several worker agents that call tools.",
   "takeaway": "MAESTRO fits best, because it's built for agents and their interactions. STRIDE can still help name threat types within each component."},
  {"title": "Illustrative scenario: Only outsiders",
   "scenario": "A RAG threat model lists only external hackers.",
   "takeaway": "Add insiders, compromised content sources, poisoned documents, supply chain dependencies and agents with valid credentials."},
 ],
 "cases": [
  {"title": "Bypassing an AI antivirus by appending strings (2019)",
   "body": "On July 18, 2019, researchers at Skylight Cyber disclosed that Cylance's machine-learning antivirus could be bypassed by appending a particular set of strings to a malicious file, causing it to be classified as benign. Because the attacker only had to append strings rather than rewrite the malware, even unsophisticated attackers could use it. Researchers reported about 85% success, and Cylance's internal testing about 50%. Cylance released an automatic patch on July 21, and CERT/CC recommended defense in depth, since the patch might not cover similar techniques.",
   "lesson": "Evasion attacks on ML models are practical, not just theoretical. A threat model for any ML-based control should ask how an attacker could make bad inputs look good.",
   "source": SRC["cylance"]["title"], "url": SRC["cylance"]["url"]},
 ],
 "code": [
  code("c61_threats.py", "A STRIDE pass over a RAG agent",
       "Threats noted so far are listed for each component. The script counts which STRIDE categories haven't been considered yet.",
       "Not every category applies to every component, but each gap should be a deliberate decision. A component with nothing noted is a red flag."),
 ],
 "terms": [
  {"term": "STRIDE", "definition": "Spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege."},
  {"term": "PASTA", "definition": "A risk-centric threat modeling method tied to business impact."},
  {"term": "MAESTRO", "definition": "CSA's threat modeling framework for agentic and multi-agent AI, built on seven layers."},
  {"term": "MITRE ATLAS", "definition": "A knowledge base of adversary tactics and techniques against AI, based on real attacks and demonstrations."},
  {"term": "Evasion attack", "definition": "Crafting inputs so a model misclassifies them, such as malware labeled benign."},
 ],
 "check": [
  {"q": "Which method is built for agentic and multi-agent systems?", "a": "MAESTRO."},
  {"q": "According to the CSA, what does STRIDE miss for agentic AI?", "a": "AI-specific threats such as adversarial ML and data poisoning, and interactions between multiple agents."},
  {"q": "How did researchers bypass Cylance's AI antivirus?", "a": "By appending a particular set of strings to malicious files."},
 ],
 "sources": [SRC["maestro"], SRC["atlas"], SRC["cylance"]],
}

L["6.2"] = {
 "sections": [
  {"title": "Security in every stage", "body":
   "A secure AI development lifecycle builds security into data collection, training, evaluation, deployment and monitoring, rather than adding a review at the end. NIST SP 800-218A, published July 2024, extends NIST's Secure Software Development Framework with practices specific to AI model development. It's written for producers of AI models, producers of AI systems that use them, and acquirers of those systems (NIST SP 800-218A)."},
  {"title": "Version everything that changes behavior", "body":
   "Models, datasets, prompts, retrieval indexes and guardrail settings all change how the system behaves. Version them together, so you can reproduce any past state and roll back to it. Put prompt changes through the same review as code changes."},
  {"title": "Separate and stage", "body":
   "Keep development, staging and production separate, with their own credentials and data. Apply least privilege and secure every API integration. Release in stages. Canary releases give a small share of users the new version first. Blue/green switches traffic between two full environments. Shadow deployments send copies of live traffic to the new version without showing its answers. Define in advance which metrics trigger rollback."},
 ],
 "examples": [
  {"title": "Illustrative scenario: \"Just a prompt tweak\"",
   "scenario": "A product manager edits the system prompt in production to make answers friendlier. Safety refusals drop sharply.",
   "takeaway": "Prompt changes need change control: review, testing against safety cases and a staged rollout."},
  {"title": "Illustrative scenario: Which index was live?",
   "scenario": "After a bad answer, the team can't tell which version of the retrieval index was in use last Tuesday.",
   "takeaway": "Version indexes with models and prompts, and log which versions served each request."},
 ],
 "cases": [
  {"title": "A change that passed staging took down production (2024)",
   "body": "On December 11, 2024, a new telemetry service caused an outage of about four hours and 22 minutes across OpenAI's API, ChatGPT and Sora. The change had worked in staging, but the problem only appeared in clusters above a certain size, and the largest weren't tested. Pre-deployment checks looked at CPU and memory but not the load on the Kubernetes API servers. OpenAI committed to phased rollouts with monitoring of control plane health, and to deliberately rolling out bad changes in testing to confirm detection and rollback work.",
   "lesson": "Staging rarely matches production exactly. Staged rollouts with the right health metrics and tested rollback limit the damage when something slips through.",
   "source": SRC["openai_outage"]["title"], "url": SRC["openai_outage"]["url"]},
 ],
 "code": [
  code("c62_canary.py", "A canary rollout with automatic rollback",
       "A new model gets 1%, then 5%, then 25% of traffic. At each stage its unsafe-output rate is compared with the current model's.",
       "At 25% the rate is well above the allowed limit, so the rollout stops and rolls back before most users see it. The tolerance is an example."),
 ],
 "terms": [
  {"term": "Secure AIDLC", "definition": "An AI development lifecycle with security built into every stage."},
  {"term": "Canary release", "definition": "Giving a new version to a small share of users first, then expanding."},
  {"term": "Blue/green deployment", "definition": "Two full environments; traffic switches between them for fast rollback."},
  {"term": "Shadow deployment", "definition": "Sending copies of live traffic to a new version without using its answers."},
 ],
 "check": [
  {"q": "What does NIST SP 800-218A extend?", "a": "The Secure Software Development Framework (SP 800-218), with practices for AI model development."},
  {"q": "Which rollout shows the new model's answers to no users?", "a": "Shadow deployment."},
  {"q": "Why version retrieval indexes with models and prompts?", "a": "They all change behavior, so you need them together to reproduce or roll back a state."},
 ],
 "sources": [SRC["sp800218a"], SRC["openai_outage"]],
}

L["6.3"] = {
 "sections": [
  {"title": "Procurement is a security control", "body":
   "Buying or downloading a model is a decision to trust its maker. Assess vendors through independent evidence, such as certifications, assessment reports and testing results, not marketing claims."},
  {"title": "Read the license", "body":
   "\"Open\" models come with very different terms. For example, the Llama 2 Community License requires companies with more than 700 million monthly active users to request a separate license from Meta, and bars using Llama 2's outputs to improve any other large language model (Llama 2 Community License). Settle data ownership, licensing and legal terms before you build on a model."},
  {"title": "Verify what you received", "body":
   "Check cryptographic hashes and digital signatures against what the publisher released, and keep an AI bill of materials covering hardware, software, models and data dependencies, so you can tell what's affected when a problem is found."},
 ],
 "examples": [
  {"title": "Illustrative scenario: Training on outputs",
   "scenario": "A team plans to generate training data with an open-weight model and use it to fine-tune a different model.",
   "takeaway": "Check the license first. Some licenses forbid using outputs to improve other models."},
  {"title": "Illustrative scenario: The mirror download",
   "scenario": "A model is downloaded from a fast third-party mirror instead of the publisher's site.",
   "takeaway": "Compare its hash or signature with the publisher's. If it doesn't match, don't use it."},
 ],
 "cases": [
  {"title": "License terms that limit \"open\" models (2023)",
   "body": "Meta released Llama 2 on July 18, 2023 under its Llama 2 Community License. Its additional commercial terms say that if a licensee's products had more than 700 million monthly active users in the preceding calendar month, it must request a license from Meta. Another clause prohibits using the output of the Llama materials to improve any other large language model, other than Llama 2 or its derivatives.",
   "lesson": "Model licenses can limit who may use a model and what its outputs may be used for. Legal review belongs in AI procurement, even for models that are free to download.",
   "source": SRC["llama2"]["title"], "url": SRC["llama2"]["url"]},
 ],
 "code": [
  code("c63_license.py", "Checking license fit and file integrity",
       "Recorded license terms are compared with how the team plans to use the model, and the received file is checked against the publisher's hash.",
       "The terms are recorded by legal review and modeled on common clauses. The check catches a planned use the license doesn't allow."),
 ],
 "terms": [
  {"term": "Pedigree", "definition": "Where a model came from and how it was built."},
  {"term": "Open-weight model", "definition": "A model whose weights are published. It may still carry license restrictions."},
  {"term": "Digital signature", "definition": "Proof that a file came from a specific publisher and hasn't changed."},
  {"term": "AI-BOM", "definition": "AI bill of materials listing hardware, software, models and data dependencies."},
 ],
 "check": [
  {"q": "Does \"open weights\" mean any use is allowed?", "a": "No. Licenses vary and some restrict commercial scale or how outputs may be used."},
  {"q": "What user threshold does the Llama 2 license set for needing a separate license?", "a": "More than 700 million monthly active users in the preceding calendar month."},
  {"q": "What does verifying a signature prove?", "a": "That the file came from the publisher and wasn't altered, not that it's accurate or fair."},
 ],
 "sources": [SRC["llama2"]],
}

L["6.4"] = {
 "sections": [
  {"title": "Authorization first", "body":
   "Before any testing, agree the scope, objectives, scenarios and rules of engagement, and get written authorization from someone with the authority to give it. Include safeguards for systems that take real actions, such as sending email or moving money."},
  {"title": "What to test", "body":
   "For GenAI, RAG and agentic systems, test direct and indirect prompt injection, jailbreaks, data leakage, retrieval poisoning, tool abuse and excessive agency. Include every data source the system reads, since each one can carry injected instructions."},
  {"title": "Lessons from 100 products", "body":
   "Microsoft's AI Red Team drew eight lessons from red teaming more than 100 generative AI products. Among them: understand what the system can do and where it's applied, \"you don't have to compute gradients to break an AI system\", AI red teaming is not safety benchmarking, automation helps cover more of the risk landscape, and the human element is crucial (Bullwinkel et al., 2025). In practice, combine automated tools for scale with skilled people for creative, context-specific attacks."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The email agent",
   "scenario": "Testers want to see if injected text can make an agent send email. The agent is connected to a real mail system.",
   "takeaway": "Test in a sandbox or with safe recipients so tests can't cause real harm, and agree this in the rules of engagement."},
  {"title": "Illustrative scenario: Only the chat box",
   "scenario": "A test plan covers only prompts typed into the chat interface.",
   "takeaway": "Add indirect injection through documents, web pages, emails and tool outputs the system reads."},
 ],
 "cases": [
  {"title": "Skeleton Key jailbreak (2024)",
   "body": "On June 26, 2024, Microsoft described Skeleton Key, a multi-turn jailbreak that asks a model to expand its behavior guidelines so it answers any request with a warning instead of refusing. In April and May 2024, Microsoft tested it against several major models from Meta, Google, OpenAI, Mistral, Anthropic and Cohere, and the affected models complied across risk categories. Microsoft shared the findings with the vendors before publishing, described layered mitigations such as input filtering, system messages, output filtering and abuse monitoring, and added the technique to its open-source red-teaming tool, PyRIT.",
   "lesson": "Red teaming finds weaknesses that apply across many models. Responsible disclosure and adding new techniques to automated tools turn one finding into wider protection.",
   "source": SRC["skeleton"]["title"], "url": SRC["skeleton"]["url"]},
 ],
 "code": [
  code("c64_redteam.py", "Automated variants against a simple filter",
       "One harmless probe is rewritten six ways, and each version is sent to a keyword filter.",
       "Simple rewrites get past keyword matching half the time. Automation finds gaps like these quickly; people find the creative ones."),
 ],
 "terms": [
  {"term": "Rules of engagement", "definition": "The agreed scope, methods, limits and contacts for a test."},
  {"term": "Red teaming", "definition": "Testing a system the way a real attacker would."},
  {"term": "Jailbreak", "definition": "Getting a model to ignore its safety rules."},
  {"term": "Threat-informed testing", "definition": "Tests based on how real attackers operate."},
 ],
 "check": [
  {"q": "What must be in place before AI red teaming starts?", "a": "Agreed scope and rules of engagement, and written authorization."},
  {"q": "Is AI red teaming the same as safety benchmarking?", "a": "No. Microsoft's AI Red Team lists that as one of its lessons."},
  {"q": "What did Microsoft do before publishing Skeleton Key?", "a": "It shared the findings with affected vendors."},
 ],
 "sources": [SRC["msredteam"], SRC["skeleton"]],
}

L["6.5"] = {
 "sections": [
  {"title": "Triage", "body":
   "Rate each finding by severity, exploitability, reproducibility and business impact. LLMs don't give the same answer every time, so report how often an attack works over repeated attempts, with the conditions and exact steps, rather than \"works\" or \"doesn't work\"."},
  {"title": "Vulnerability or limitation?", "body":
   "Separate security vulnerabilities, such as data leaking across users or an agent taking unauthorized actions, from model limitations, such as hallucinations or misreading handwriting. Some important findings aren't security issues at all, like biased hiring recommendations, and should go to the right owners, such as responsible AI or compliance teams."},
  {"title": "Map and communicate", "body":
   "Map findings to shared references such as MITRE ATLAS and the OWASP Top 10 for LLM Applications, so others can understand and compare them. Keep evidence: exact prompts, responses, timestamps, model version and configuration. Engineers need root cause and reproduction steps; executives need business impact and the decisions required."},
 ],
 "examples": [
  {"title": "Illustrative scenario: 2 out of 50",
   "scenario": "A jailbreak worked in 2 of 50 attempts. Someone suggests leaving it out of the report.",
   "takeaway": "Report it with the rate and conditions. Attackers can simply retry, so a low rate isn't the same as no risk."},
  {"title": "Illustrative scenario: Two readers",
   "scenario": "The same injection finding needs to go to the engineering team and the board.",
   "takeaway": "Engineers get the reproduction steps and the fix. The board gets the business impact, how likely it is and what decision or funding is needed."},
 ],
 "cases": [
  {"title": "Disclosing a finding that affected many vendors (2024)",
   "body": "Microsoft's Skeleton Key write-up shows several reporting practices. It named the affected models and the testing period (April to May 2024), explained the conditions, noting for example that GPT-4 resisted unless the request was placed in a user-defined system message, shared the findings with vendors before publishing and listed mitigations for each layer.",
   "lesson": "A useful finding states exactly what was tested, under what conditions, what happened and what to do about it.",
   "source": SRC["skeleton"]["title"], "url": SRC["skeleton"]["url"]},
 ],
 "code": [
  code("c65_rate.py", "Reporting success rates honestly",
       "Three findings are reported as success counts with a 95% confidence interval (Wilson score).",
       "2 of 50 could plausibly be as high as 13%. A 1-in-5 result is very uncertain, so run more attempts before rating it."),
 ],
 "terms": [
  {"term": "Reproducibility", "definition": "How reliably a finding can be triggered again."},
  {"term": "Model limitation", "definition": "A weakness in quality, such as hallucination, without a security boundary being crossed."},
  {"term": "Confidence interval", "definition": "A range that likely contains the true rate, given limited attempts."},
  {"term": "Responsible disclosure", "definition": "Telling affected vendors privately before publishing a finding."},
 ],
 "check": [
  {"q": "A jailbreak works 2 times in 50. How should it be reported?", "a": "With the success rate, conditions and reproduction steps, not dropped or rounded to \"always\"."},
  {"q": "Is a hallucination a security vulnerability?", "a": "Usually it's a model limitation, unless it crosses a security boundary or enables harm."},
  {"q": "Why map findings to MITRE ATLAS or OWASP?", "a": "So others can understand, compare and track them using shared terms."},
 ],
 "sources": [SRC["skeleton"]],
}

L["6.6"] = {
 "sections": [
  {"title": "Targeted and general mitigations", "body":
   "Targeted mitigations address a specific attack. Adversarial training trains a model on attack examples. Madry and colleagues framed it as robust optimization and reported significantly improved resistance to a wide range of adversarial attacks, describing it as a stepping stone toward fully resistant models, not the end point (Madry et al., 2017). Provenance tracking and data validation counter poisoning. General controls, such as filtering, sandboxing, least privilege and rate limiting, help across many attacks."},
  {"title": "Know the limits", "body":
   "Detection-style mitigations have limits. OpenAI withdrew its classifier for AI-written text on July 20, 2023 \"due to its low rate of accuracy\". In its evaluation, it flagged only 26% of AI-written text while wrongly flagging 9% of human-written text, and OpenAI noted that AI-written text can be edited to evade it (OpenAI, 2023). Similar limits apply to watermarks, which editing or paraphrasing can weaken."},
  {"title": "Prioritize, validate, monitor", "body":
   "Prioritize mitigations by risk reduced, feasibility and business impact. Validate each one with regression tests, checking both that the fix works and that existing safety behavior didn't break. Then monitor residual risk and give it an owner; few mitigations remove a risk completely."},
 ],
 "examples": [
  {"title": "Illustrative scenario: 40% to 5%",
   "scenario": "A filter cuts an injection's success rate from 40% to 5%. The team wants to close the finding.",
   "takeaway": "Decide whether 5% is within risk appetite. If not, add layers, such as limiting the agent's permissions. Either way, keep monitoring."},
  {"title": "Illustrative scenario: The expensive fix first",
   "scenario": "The team plans to retrain the model before doing anything else.",
   "takeaway": "Cheaper controls, such as narrowing tool permissions or requiring approval for payments, may cut more risk sooner. Rank options by risk reduced for the effort."},
 ],
 "cases": [
  {"title": "OpenAI withdraws its AI-text classifier (2023)",
   "body": "OpenAI released a classifier to indicate whether text was AI-written. On its challenge set, it correctly flagged 26% of AI-written text as likely AI-written and wrongly labeled 9% of human-written text as AI-written. OpenAI noted that AI-written text could be edited to evade it. On July 20, 2023, OpenAI made it unavailable \"due to its low rate of accuracy\" and said it was researching better ways to trace where text comes from.",
   "lesson": "Measure how well a mitigation actually works, including false positives, before relying on it. Retire controls that don't perform, and layer others.",
   "source": SRC["classifier"]["title"], "url": SRC["classifier"]["url"]},
 ],
 "code": [
  code("c66_mitigate.py", "Ranking mitigations and estimating residual risk",
       "Four mitigations are ranked by risk reduction per unit of effort. Then the remaining risk is estimated after applying the top three.",
       "The estimate assumes the controls work independently, which is rarely exactly true, so treat it as a rough guide. The point stands: some risk remains and needs an owner."),
 ],
 "terms": [
  {"term": "Adversarial training", "definition": "Training a model on attack examples to make it more robust."},
  {"term": "Residual risk", "definition": "The risk left after mitigations are in place."},
  {"term": "Regression testing", "definition": "Re-running existing tests to confirm a change didn't break anything."},
  {"term": "Defense in depth", "definition": "Layering several controls so one failure isn't enough for an attack to succeed."},
 ],
 "check": [
  {"q": "Does adversarial training eliminate adversarial risk?", "a": "No. It improves robustness, but Madry et al. called it a stepping stone, not complete protection."},
  {"q": "Why did OpenAI withdraw its AI-text classifier?", "a": "Because of its low rate of accuracy."},
  {"q": "What should happen after a mitigation is deployed?", "a": "Regression testing, then monitoring of residual risk with a named owner."},
 ],
 "sources": [SRC["madry"], SRC["classifier"]],
}
