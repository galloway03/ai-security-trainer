"""Domain 5 lesson enrichment. Code snippets are read from lessons/code and were executed to capture output.

Every factual claim names its source in parentheses, and each source below was opened and checked.
Worked examples are made up for teaching and are titled "Illustrative scenario".
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from d1 import code  # same runner: executes the snippet and stores its real output

SRC = {
    "tay": {"title": "Microsoft: Learning from Tay's introduction (March 25, 2016)", "url": "https://blogs.microsoft.com/blog/2016/03/25/learning-tays-introduction/"},
    "openai_state": {"title": "OpenAI: Disrupting malicious uses of AI by state-affiliated threat actors (Feb 14, 2024)", "url": "https://openai.com/index/disrupting-malicious-uses-of-ai-by-state-affiliated-threat-actors/"},
    "llmjacking": {"title": "Sysdig: LLMjacking, stolen cloud credentials used in new AI attack (May 6, 2024)", "url": "https://www.sysdig.com/blog/llmjacking-stolen-cloud-credentials-used-in-new-ai-attack"},
    "probllama": {"title": "Wiz: Probllama, Ollama remote code execution vulnerability CVE-2024-37032 (June 24, 2024)", "url": "https://www.wiz.io/blog/probllama-ollama-vulnerability-cve-2024-37032"},
    "sp80061": {"title": "NIST SP 800-61 Rev. 3: Incident Response Recommendations and Considerations (April 2025)", "url": "https://csrc.nist.gov/pubs/sp/800/61/r3/final"},
    "dpd": {"title": "The Register: DPD chatbot goes rogue (Jan 23, 2024)", "url": "https://www.theregister.com/2024/01/23/dpd_chatbot_goes_rogue"},
    "gemini": {"title": "Google: Gemini image generation got it wrong. We'll do better. (Feb 23, 2024)", "url": "https://blog.google/products/gemini/gemini-image-generation-issue/"},
    "openai_outage": {"title": "OpenAI status page: incident write-up (Dec 11, 2024)", "url": "https://status.openai.com/incidents/ctrsv3lwd797/write-up"},
}

L = {}

L["5.1"] = {
 "sections": [
  {"title": "Ready before release", "body":
   "Operational readiness means the people, rules and practice are in place before an AI system goes live. Define roles such as model owner, data owner, MLOps and SecOps, and apply least privilege and separation of duties to the people running the system."},
  {"title": "Release criteria", "body":
   "Agree in advance what \"safe to release\" means. Examples include a human override path that works, reject-rate thresholds that trigger review, passing abuse and safety tests, and monitoring that's switched on before launch, not after."},
  {"title": "Configuration you might forget", "body":
   "System prompts, model versions, retrieval settings and guardrail thresholds change behavior as much as code does. Treat them as configuration items: record approved values, control changes and check for drift."},
  {"title": "Rehearse", "body":
   "Tabletop exercises walk a team through scenarios such as data poisoning or model tampering, so roles, playbooks and escalation paths are tested before a real incident. Include SecOps, MLOps, data science, legal and communications."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The quiet settings change",
   "scenario": "To reduce complaints about refusals, someone raises a content filter's blocking threshold in production without a change ticket.",
   "takeaway": "Guardrail settings are configuration items. A drift check would flag the change, and change control would have required review and testing first."},
  {"title": "Illustrative scenario: Tabletop on poisoning",
   "scenario": "During a tabletop, the team realizes nobody knows who can approve taking the fraud model offline on a weekend.",
   "takeaway": "That's what tabletops are for. Name the decision-maker and a backup, and add them to the playbook."},
 ],
 "cases": [
  {"title": "Microsoft's Tay chatbot (2016)",
   "body": "Microsoft launched Tay, a Twitter chatbot aimed at 18- to 24-year-olds in the US, in March 2016. Within the first 24 hours, \"a coordinated attack by a subset of people exploited a vulnerability in Tay,\" and it posted highly inappropriate content. Microsoft said it had built in filtering, run user studies and stress-tested Tay, but missed this specific attack. It took Tay offline and said it would return only when Microsoft could better anticipate malicious intent.",
   "lesson": "Testing can't anticipate every abuse. Readiness also means monitoring from minute one, a fast way to take the system down and a team that knows who decides.",
   "source": SRC["tay"]["title"], "url": SRC["tay"]["url"]},
 ],
 "code": [
  code("c51_configdrift.py", "Checking AI configuration for drift",
       "The approved system prompt, model version and guardrail settings are baselined by hash. Then the running guardrail settings are compared.",
       "Any unapproved change shows up as drift, even if it looks small. Investigate, then either approve it through change control or roll it back."),
 ],
 "terms": [
  {"term": "Configuration item", "definition": "Anything whose change alters system behavior and so needs change control, including prompts and guardrail settings."},
  {"term": "Release criteria", "definition": "Conditions a system must meet before it goes live."},
  {"term": "Tabletop exercise", "definition": "A discussion-based walkthrough of an incident scenario to test plans and roles."},
  {"term": "Reject rate", "definition": "How often a system refuses or blocks requests. Sudden changes are worth reviewing."},
 ],
 "check": [
  {"q": "Is a system prompt a configuration item?", "a": "Yes. It changes behavior, so it needs baselining and change control."},
  {"q": "What did Microsoft say it had done before launching Tay?", "a": "Built in filtering, run user studies with diverse groups and stress-tested it, yet still missed the attack."},
  {"q": "What's the main purpose of a tabletop exercise?", "a": "To test playbooks, roles and decisions before a real incident."},
 ],
 "sources": [SRC["tay"]],
}

L["5.2"] = {
 "sections": [
  {"title": "Log the interaction trail", "body":
   "AI incidents are investigated through the interaction trail: prompts, completions, retrieved content, tool calls and their parameters, model and prompt versions, and API traffic. A session ID ties them together, so you can follow a prompt to the document it retrieved and the tool call it caused."},
  {"title": "Correlate and protect", "body":
   "Send AI events to the SIEM, where they can be correlated with identity, network and endpoint data and enriched with threat intelligence. Automate common responses with SOAR. Protect log integrity with write-once storage or hash chaining, and document how evidence was collected."},
  {"title": "Privacy in telemetry", "body":
   "Prompts can contain personal data and secrets. Mask or tokenize sensitive values, limit who can read raw logs and set retention periods, rather than turning off prompt logging. Without the logs, you can't investigate."},
 ],
 "examples": [
  {"title": "Illustrative scenario: No prompt logs",
   "scenario": "An agent sent customer data to an outside address. Prompt logging was off for privacy reasons, so nobody can tell what caused it.",
   "takeaway": "Mask sensitive fields and restrict access instead of not logging. The evidence is needed to find the cause."},
  {"title": "Illustrative scenario: Connecting the dots",
   "scenario": "The SIEM shows an odd login, and separately an agent made an unusual export. They happened in the same session.",
   "takeaway": "Correlating by session and identity turns two weak signals into one clear incident."},
 ],
 "cases": [
  {"title": "Disrupting state-affiliated misuse of AI (2024)",
   "body": "On February 14, 2024, OpenAI said that, working with Microsoft Threat Intelligence, it had disrupted five state-affiliated actors linked to China, Iran, North Korea and Russia, and terminated their accounts. Their uses included researching companies and tools, debugging code, generating scripts and drafting likely phishing content. OpenAI said its models offered \"only limited, incremental capabilities for malicious cybersecurity tasks.\" It described dedicated teams that monitor, investigate and disrupt such use, and share information with industry partners.",
   "lesson": "Misuse can only be found if usage is logged, monitored and investigated. Telemetry plus threat intelligence is what makes that possible.",
   "source": SRC["openai_state"]["title"], "url": SRC["openai_state"]["url"]},
 ],
 "code": [
  code("c52_logs.py", "Linked, masked and tamper-evident logs",
       "Three events in one session are logged with masking. Each record includes the hash of the previous one. Then one record is edited.",
       "The session ID links the prompt to the tool call. Changing any earlier record breaks the chain, so tampering shows up. Production systems also use write-once storage."),
 ],
 "terms": [
  {"term": "Interaction trail", "definition": "The linked record of prompts, retrievals, outputs and tool calls in a session."},
  {"term": "SIEM", "definition": "Security information and event management: collects and correlates security events."},
  {"term": "SOAR", "definition": "Security orchestration, automation and response: automates response steps."},
  {"term": "Hash chaining", "definition": "Including each record's hash in the next, so any change is detectable."},
 ],
 "check": [
  {"q": "What links a prompt to the tool call it caused?", "a": "A shared session ID in the logs."},
  {"q": "Should prompt logging be turned off to protect privacy?", "a": "No. Mask sensitive data and restrict access, but keep the evidence."},
  {"q": "How did OpenAI describe the capability gain for the state actors it disrupted?", "a": "Only limited, incremental capabilities for malicious cybersecurity tasks."},
 ],
 "sources": [SRC["openai_state"]],
}

L["5.3"] = {
 "sections": [
  {"title": "Where to watch", "body":
   "Runtime detection covers inputs, retrieval, outputs and resource use. Inputs can carry injection attempts. Retrieval can pull poisoned content. Outputs can leak secrets or personal data. Resource use, such as tokens, calls and cost, can reveal abuse or exhaustion attacks."},
  {"title": "Identities and agents", "body":
   "Watch for unknown identities calling models, and for agents using unusual tools, parameters or frequencies. Baseline what normal looks like for each agent so deviations stand out. Monitor the integrity of data, knowledge bases, models and pipelines, not just traffic."},
  {"title": "AI helping SecOps", "body":
   "AI-driven tools, such as user and entity behavior analytics (UEBA), automated triage and assisted threat hunting, help security teams keep up with the volume of AI telemetry."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The overnight spike",
   "scenario": "A service account that normally uses about 10,000 tokens a day uses 300,000 overnight, all from a new IP range.",
   "takeaway": "Treat it as a possible stolen credential: alert, check the source, and rotate the key if it isn't explained."},
  {"title": "Illustrative scenario: A key in the answer",
   "scenario": "A coding assistant's answer includes a string that looks like an AWS access key.",
   "takeaway": "Output scanning should block or mask it and raise an alert, then find where the key came from and rotate it."},
 ],
 "cases": [
  {"title": "LLMjacking: stolen cloud keys used to run LLMs (2024)",
   "body": "On May 6, 2024, Sysdig described attackers who stole cloud credentials from a system running a vulnerable version of Laravel, then used them to look for hosted LLMs. A script tested the credentials against ten AI services. To check access quietly, they sent requests with an invalid parameter, so a validation error confirmed the model was enabled without running a real prompt. They also checked logging settings. Signs pointed to reselling access while the victim paid. Sysdig estimated worst-case costs of over $46,000 a day, and recommended model invocation logging, which captures prompts, responses and token counts.",
   "lesson": "Token use and model invocation patterns are security signals. Log model calls, alert on unusual volume or errors and protect the credentials that unlock them.",
   "source": SRC["llmjacking"]["title"], "url": SRC["llmjacking"]["url"]},
 ],
 "code": [
  code("c53_detect.py", "Two runtime detections",
       "Each identity's token use today is compared with its own history. Then a model output is scanned for secret-like strings.",
       "The alert threshold is the mean plus three standard deviations, a common starting point. Tune it to your traffic and pair it with context such as source IP."),
 ],
 "terms": [
  {"term": "Baseline", "definition": "A record of normal behavior used to spot deviations."},
  {"term": "UEBA", "definition": "User and entity behavior analytics: finds unusual behavior by users, devices and services."},
  {"term": "LLMjacking", "definition": "Using stolen credentials to run someone else's paid AI model access."},
  {"term": "Exhaustion attack", "definition": "Consuming compute, tokens or budget to cause cost or outages."},
 ],
 "check": [
  {"q": "Name four places runtime detection should watch.", "a": "Inputs, retrieval, outputs and resource use."},
  {"q": "How did the LLMjacking attackers check model access without running prompts?", "a": "They sent requests with an invalid parameter; a validation error showed the model was enabled."},
  {"q": "Why baseline each agent separately?", "a": "Normal behavior differs by agent, so a shared threshold misses unusual use by low-volume agents."},
 ],
 "sources": [SRC["llmjacking"]],
}

L["5.4"] = {
 "sections": [
  {"title": "A register for AI weaknesses", "body":
   "Keep a register of AI vulnerabilities and exposures alongside your usual vulnerability management. Include framework and serving software CVEs, dependency issues, known jailbreak susceptibility and model weaknesses found in testing."},
  {"title": "Prioritize by context", "body":
   "Severity scores alone don't tell you what to fix first. Weigh how exposed the system is, for example internet-facing or isolated, and what the business impact would be. A critical flaw on an isolated lab machine can matter less than a moderate one on a public service."},
  {"title": "When there's no patch", "body":
   "Some AI weaknesses can't be patched. A model's tendency to follow injected instructions has no single fix, and a legacy model may no longer be updated. Use compensating controls, such as input and output filters, tighter permissions and usage limits, until the model is retired. Measure posture continuously, not once a year."},
 ],
 "examples": [
  {"title": "Illustrative scenario: Two criticals",
   "scenario": "A 9.8 flaw affects a notebook library on an isolated research machine. A 9.1 flaw affects the internet-facing inference server.",
   "takeaway": "Patch the inference server first. Exposure and impact set priority, not the score alone."},
  {"title": "Illustrative scenario: The model can't be fixed",
   "scenario": "A legacy model that supports a key process is known to be easy to jailbreak, and the vendor no longer updates it.",
   "takeaway": "Record the risk, add filters and narrow its permissions, restrict who can use it and plan its retirement."},
 ],
 "cases": [
  {"title": "Probllama: remote code execution in Ollama (2024)",
   "body": "Wiz found a path traversal flaw, CVE-2024-37032, in Ollama, a popular tool for running models locally. A malicious model manifest could write files outside the intended folder, which Wiz chained into remote code execution. Wiz reported it on May 5, 2024, and Ollama released a fix on May 8. The default Linux install listens only on localhost, but Docker deployments run as root and listen on all interfaces, and Ollama has no built-in authentication. Wiz found more than 1,000 exposed Ollama servers. It advised upgrading to 0.1.34 or later and putting Ollama behind an authenticating proxy.",
   "lesson": "AI serving tools are software with ordinary vulnerabilities. How a tool is deployed, and whether it's exposed, can matter as much as the flaw itself.",
   "source": SRC["probllama"]["title"], "url": SRC["probllama"]["url"]},
 ],
 "code": [
  code("c54_prioritize.py", "Prioritizing by exposure and impact",
       "Four AI weaknesses are ranked by exposure multiplied by business impact. Their severity scores are shown for comparison.",
       "The 9.8 drops to last because the machine is isolated. Two items have no score at all, but still rank high because they're exposed. The weights are examples."),
 ],
 "terms": [
  {"term": "Vulnerability register", "definition": "A tracked list of known weaknesses with owners, status and priority."},
  {"term": "Exposure", "definition": "How reachable a vulnerable system is, for example from the internet."},
  {"term": "Compensating control", "definition": "A control that reduces risk when the main fix isn't possible."},
  {"term": "CVSS", "definition": "Common Vulnerability Scoring System: a standard severity score, without your business context."},
 ],
 "check": [
  {"q": "Why isn't a CVSS score enough to set priority?", "a": "It doesn't include your exposure or business impact."},
  {"q": "What should you do about a weakness with no patch?", "a": "Use compensating controls and usage limits, track it and plan retirement."},
  {"q": "Why were Docker deployments of Ollama riskier?", "a": "They ran as root and listened on all interfaces, and Ollama has no built-in authentication."},
 ],
 "sources": [SRC["probllama"]],
}

L["5.5"] = {
 "sections": [
  {"title": "Classify and escalate", "body":
   "Classify AI incidents by type, such as prompt injection, jailbreak, data poisoning, model theft or data leakage, so the right playbook runs. Escalate across SecOps, MLOps, data science, legal and compliance, because privacy or regulatory notification deadlines may apply. NIST SP 800-61 Rev. 3, published April 2025, ties incident response to the CSF 2.0 functions, so response is part of overall risk management, not a separate process (NIST SP 800-61r3)."},
  {"title": "Contain", "body":
   "If harm is happening now, stop it first. AI containment options include rolling back to a known-good model, disabling a tool or feature, adding rate limits, isolating endpoints, revoking credentials, suspending pipelines and stopping agents."},
  {"title": "Preserve evidence first, where you can", "body":
   "Before rolling back or deleting, capture what you need to investigate: model weights, configurations, system prompts, guardrail settings, dataset snapshots and logs, with hashes and timestamps. Rolling back first can destroy the evidence of what went wrong."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The agent is still running",
   "scenario": "An agent is sending customer records to an outside address right now.",
   "takeaway": "Stop the harm first: disable the agent or its tool and revoke its credentials. Then preserve its configuration and logs before changing anything else."},
  {"title": "Illustrative scenario: Roll back or keep?",
   "scenario": "A poisoned model is suspected. An engineer wants to roll back immediately and delete the bad version.",
   "takeaway": "Copy and hash the suspect model and its configuration first. Then roll back. Deleting it would remove the evidence needed for root cause analysis."},
 ],
 "cases": [
  {"title": "DPD disables its chatbot (2024)",
   "body": "In January 2024, a customer trying to reach a person found he could get DPD's chatbot to swear, write poems calling the company useless and call DPD \"the worst delivery firm in the world.\" He shared the exchanges on social media. DPD said \"an error occurred after a system update\", that the AI element was immediately disabled and was being updated, and that it had run the AI element successfully for several years.",
   "lesson": "Fast containment means being able to switch off the AI part of a service quickly, while the rest keeps working. Updates are also a common trigger, so test behavior after every change.",
   "source": SRC["dpd"]["title"], "url": SRC["dpd"]["url"]},
 ],
 "code": [
  code("c55_preserve.py", "Preserve, then roll back",
       "A rollback step refuses to run until the suspect model and its configuration have been copied, hashed and time-stamped.",
       "Building the order into the tooling means nobody has to remember it under pressure."),
 ],
 "terms": [
  {"term": "Containment", "definition": "Actions that stop an incident from spreading or causing more harm."},
  {"term": "Evidence preservation", "definition": "Capturing artifacts with hashes and timestamps before they change."},
  {"term": "Kill switch", "definition": "A way for a person to stop an AI system or feature immediately."},
  {"term": "Escalation path", "definition": "Who gets involved, in what order, as an incident grows."},
 ],
 "check": [
  {"q": "An agent is actively exfiltrating data. What comes first?", "a": "Stop the harm: disable the agent or tool and revoke credentials. Then preserve evidence."},
  {"q": "Why preserve a suspect model before rolling back?", "a": "Rolling back or deleting can destroy the evidence needed to find the root cause."},
  {"q": "Why involve legal early in some AI incidents?", "a": "Privacy or regulatory notification deadlines may apply."},
 ],
 "sources": [SRC["sp80061"], SRC["dpd"]],
}

L["5.6"] = {
 "sections": [
  {"title": "Find the real cause", "body":
   "Reconstruct the chain of events, for example from poisoned data to a changed model to a harmful output, or from an untrusted document to an injected instruction to a tool call. Build a forensic timeline from logs and artifacts, then identify the root cause, not just the symptom."},
  {"title": "Attribution isn't required", "body":
   "Knowing exactly who attacked you is often hard. You don't need it to remove the cause and make the system safe."},
  {"title": "Eradicate, then prove it's safe", "body":
   "Eradication can mean cleaning data, retraining from a verified dataset, patching, rotating credentials or rebuilding a vector store. Before the system returns, run safety regression tests. Check both that the attack is blocked and that normal use still works; a fix that refuses legitimate requests is a new problem."},
 ],
 "examples": [
  {"title": "Illustrative scenario: Retrain on what?",
   "scenario": "After a poisoning incident, the team plans to retrain on the latest dataset snapshot.",
   "takeaway": "If that snapshot still contains the poisoned records, retraining brings the problem back. Clean the data first and verify it against a known-good version."},
  {"title": "Illustrative scenario: The over-correction",
   "scenario": "A fix blocks the injection attack, but now the assistant refuses half of normal password-reset questions.",
   "takeaway": "The regression suite should include benign requests too. Tune the fix until both pass."},
 ],
 "cases": [
  {"title": "Google pauses Gemini's image generation of people (2024)",
   "body": "On February 23, 2024, Google said Gemini's image generation of people, launched three weeks earlier, had produced inaccurate or offensive results. It identified two causes: tuning meant to show a range of people didn't account for cases where that clearly wasn't appropriate, and the model became more cautious than intended, refusing some prompts and treating harmless ones as sensitive. Google paused the feature and said it would significantly improve it, with extensive testing, before turning it back on.",
   "lesson": "Root cause analysis can find more than one cause. Pause, fix the causes and test both failure modes, wrong answers and over-refusal, before reintroducing.",
   "source": SRC["gemini"]["title"], "url": SRC["gemini"]["url"]},
 ],
 "code": [
  code("c56_regress.py", "A safety regression gate",
       "A candidate fix is tested against attack prompts and normal requests. It must block every attack and serve every normal request.",
       "This candidate fails: it blocks the attacks but also refuses a normal password-reset question. That's exactly what the gate is for."),
 ],
 "terms": [
  {"term": "Root cause analysis", "definition": "Finding the underlying cause of an incident, not just its symptoms."},
  {"term": "Kill chain", "definition": "The sequence of steps from initial access to impact."},
  {"term": "Eradication", "definition": "Removing the cause of an incident from the environment."},
  {"term": "Safety regression testing", "definition": "Re-running safety and normal-use tests to confirm a fix works and nothing else broke."},
 ],
 "check": [
  {"q": "Do you need to know who attacked you before eradicating?", "a": "No. Attribution is often hard and isn't required to remove the cause."},
  {"q": "What two things should a safety regression suite check?", "a": "That attacks are blocked and that normal requests still work."},
  {"q": "What two causes did Google identify for the Gemini image issue?", "a": "Tuning that didn't account for cases where a range of people wasn't appropriate, and a model that became more cautious than intended."},
 ],
 "sources": [SRC["gemini"]],
}

L["5.7"] = {
 "sections": [
  {"title": "Restore to a trusted state", "body":
   "Recovery means returning to a state you trust: a model checkpoint verified as clean, a vector store rebuilt from verified documents, configurations restored from the approved baseline. Verify backups before restoring them, or you may restore the problem."},
  {"title": "Breakers, kill switches and fallbacks", "body":
   "A circuit breaker stops calls to a failing or misbehaving component automatically when a threshold is crossed. A kill switch is usually a stop a person triggers. Both need a fallback, such as a simpler model, a rules-based process or a human queue, so the business keeps running."},
  {"title": "Continuity and closure", "body":
   "Business continuity and disaster recovery plans should map critical AI dependencies, including outside model providers, and define what happens when each is unavailable. After an incident, hold a post-incident review, assign actions and update your register of attacker tactics, techniques and procedures. When retiring a model, delete weights and data as required, revoke keys and identities, and unlearn or retrain where needed."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The provider is down",
   "scenario": "A claims process depends on an outside model API, which goes down for hours.",
   "takeaway": "The continuity plan should already say what happens: a circuit breaker routes claims to a manual queue, and staff know the procedure."},
  {"title": "Illustrative scenario: Which backup?",
   "scenario": "A knowledge base was poisoned at some point in the last month. The newest backup is from last night.",
   "takeaway": "Restore from the latest backup verified as clean, from before the poisoning, then re-apply legitimate changes."},
 ],
 "cases": [
  {"title": "OpenAI's outage from a telemetry rollout (2024)",
   "body": "On December 11, 2024, OpenAI's API, ChatGPT and Sora were disrupted for about four hours and 22 minutes. A new telemetry service made every node in large Kubernetes clusters run heavy API operations, overwhelming the control plane and breaking DNS-based service discovery. It had worked in staging, but the largest clusters weren't tested. Fixing it needed control plane access, which the overload blocked. OpenAI's follow-up actions included phased rollouts, fault injection testing, guaranteed break-glass access and reducing dependence on the control plane.",
   "lesson": "AI services depend on ordinary infrastructure. Plan for the provider being unavailable, roll out changes in phases and make sure you can still reach the controls you need during an outage.",
   "source": SRC["openai_outage"]["title"], "url": SRC["openai_outage"]["url"]},
 ],
 "code": [
  code("c57_breaker.py", "A circuit breaker with a fallback",
       "The model provider keeps timing out. After three failures the breaker opens, and requests go straight to a staff queue.",
       "Every request still gets handled. Resetting the breaker is left to a person after the cause is understood."),
 ],
 "terms": [
  {"term": "Circuit breaker", "definition": "An automatic stop that trips when failures or anomalies cross a threshold."},
  {"term": "Fallback mode", "definition": "How the process runs when the AI component is unavailable."},
  {"term": "Clean checkpoint", "definition": "A saved model state verified as created before any compromise."},
  {"term": "TTP register", "definition": "A record of attacker tactics, techniques and procedures seen, used to improve detection."},
 ],
 "check": [
  {"q": "What's the difference between a circuit breaker and a kill switch?", "a": "A circuit breaker trips automatically at a threshold; a kill switch is usually triggered by a person."},
  {"q": "Why verify a backup before restoring it?", "a": "It may contain the compromise, so restoring it would bring the problem back."},
  {"q": "Why was OpenAI's December 2024 outage slow to fix?", "a": "Fixing it needed control plane access, which the overload had blocked."},
 ],
 "sources": [SRC["openai_outage"]],
}
