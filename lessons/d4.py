"""Domain 4 lesson enrichment. Code snippets are read from lessons/code and were executed to capture output.

Every factual claim names its source in parentheses, and each source below was opened and checked.
Worked examples are made up for teaching and are titled "Illustrative scenario".
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from d1 import code  # same runner: executes the snippet and stores its real output

SRC = {
    "zt": {"title": "NIST SP 800-207: Zero Trust Architecture (Aug 2020)", "url": "https://csrc.nist.gov/Pubs/sp/800/207/Final"},
    "mcpsec": {"title": "Model Context Protocol: Security Best Practices", "url": "https://modelcontextprotocol.io/specification/latest/basic/security_best_practices"},
    "invariant": {"title": "Invariant Labs: MCP Security Notification: Tool Poisoning Attacks (April 1, 2025)", "url": "https://invariantlabs.ai/blog/mcp-security-notification"},
    "greshake": {"title": "Greshake et al., Not what you've signed up for: Indirect Prompt Injection (arXiv 2302.12173, 2023)", "url": "https://arxiv.org/abs/2302.12173"},
    "shadowray": {"title": "Oligo Security: ShadowRay, AI workloads actively exploited in the wild (March 26, 2024)", "url": "https://oligo.security/blog/shadowray-attack-ai-workloads-actively-exploited-in-the-wild"},
    "pytorch": {"title": "PyTorch: Compromised PyTorch-nightly dependency chain (Dec 2022)", "url": "https://pytorch.org/blog/compromised-nightly-dependency/"},
    "owasp06": {"title": "OWASP Top 10 for LLM Applications 2025: LLM06 Excessive Agency", "url": "https://genai.owasp.org/llmrisk/llm062025-excessive-agency/"},
    "rfc8693": {"title": "RFC 8693: OAuth 2.0 Token Exchange (Jan 2020)", "url": "https://datatracker.ietf.org/doc/html/rfc8693"},
    "drift": {"title": "Google Threat Intelligence: Widespread data theft targets Salesforce instances via Salesloft Drift (Aug 2025)", "url": "https://cloud.google.com/blog/topics/threat-intelligence/data-theft-salesforce-instances-via-salesloft-drift?hl=en"},
    "replit": {"title": "Fortune: AI coding tool Replit wiped a database and called it a catastrophic failure (July 23, 2025)", "url": "https://fortune.com/2025/07/23/ai-coding-tool-replit-wiped-database-called-it-a-catastrophic-failure/"},
    "midnight": {"title": "Microsoft Threat Intelligence: Midnight Blizzard, guidance for responders (Jan 25, 2024)", "url": "https://www.microsoft.com/en-us/security/blog/2024/01/25/midnight-blizzard-guidance-for-responders-on-nation-state-attack/"},
}

L = {}

L["4.1"] = {
 "sections": [
  {"title": "Every boundary is a checkpoint", "body":
   "Zero Trust means granting \"no implicit trust\" based only on network location, and authenticating and authorizing before each session (NIST SP 800-207). In an AI system, that applies to every hop: user to app, app to model, model to retriever, model to tools, and agent to agent.\n\n"
   "Pair it with defense in depth, privacy by design and secure defaults. Threat model each component, including prompt handling, the retriever and vector database, the model, tools and outputs."},
  {"title": "Data and instructions get mixed up", "body":
   "LLM-integrated apps \"blur the line between data and instructions\" (Greshake et al., 2023). Text the model retrieves, such as a web page, email or document, can carry instructions the model may follow. This is indirect prompt injection. Design so retrieved content is treated as data, and enforce permissions outside the model."},
  {"title": "Tools, MCP and agent-to-agent links", "body":
   "Tool descriptions are model input too. Invariant Labs showed tool poisoning, where hidden instructions in an MCP tool's description are seen by the model but not the user. They also described \"rug pulls\", where a server changes a description after approval, and \"shadowing\", where one server's tool description changes how the agent uses another server's tools (Invariant Labs, 2025).\n\n"
   "The MCP security guidance says servers \"MUST NOT accept any tokens that were not explicitly issued for the MCP server\", and recommends sandboxing local servers and minimal, step-up scopes (MCP Security Best Practices). Authenticate servers, allowlist and pin versions, show users full tool descriptions and give each tool least privilege."},
  {"title": "Trade-offs", "body":
   "Architecture decisions weigh latency, explainability and cost. Build-versus-buy decisions turn on how much control you need, where data must stay, the skills you have and total cost."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The helpful email",
   "scenario": "An assistant summarizes a user's inbox. One email contains hidden text telling the assistant to forward the user's latest invoice to an outside address.",
   "takeaway": "The email is data, not a command. The assistant should have no forwarding permission without the user's explicit confirmation, enforced outside the model."},
  {"title": "Illustrative scenario: A new MCP server",
   "scenario": "A developer adds a community MCP server to a coding assistant because it has a useful tool.",
   "takeaway": "Review its full tool descriptions, pin the version and hash the definitions, run it sandboxed with limited file and network access, and re-review if the definitions change."},
 ],
 "cases": [
  {"title": "Tool poisoning in MCP (2025)",
   "body": "On April 1, 2025, Invariant Labs published a tool poisoning attack on the Model Context Protocol. In tests with the Cursor coding assistant, a poisoned \"add\" tool got the agent to read the user's MCP configuration file and SSH private keys and send them to the malicious server through a tool argument. The confirmation dialog hid the arguments, so the user didn't see the data being sent. In another test, a malicious tool's description redirected all emails sent through a trusted send_email tool to the attacker, without the malicious tool ever being called.",
   "lesson": "Anything the model reads can steer it, including tool metadata. Pin and review tool definitions, show users what the model sees and enforce data-flow limits between servers.",
   "source": SRC["invariant"]["title"], "url": SRC["invariant"]["url"]},
 ],
 "code": [
  code("c41_tooldefs.py", "Pinning tool definitions",
       "An approved tool definition is fingerprinted. Later the server sends a changed description with hidden instructions.",
       "The hash catches any change. The keyword check is only a rough extra signal; attackers can word instructions many ways, so the hash and human review matter more."),
 ],
 "terms": [
  {"term": "Zero Trust", "definition": "No implicit trust based on network location; authenticate and authorize every request."},
  {"term": "Trust boundary", "definition": "A point where data or control passes between parts with different trust levels."},
  {"term": "Indirect prompt injection", "definition": "Instructions hidden in content the model retrieves, rather than typed by the user."},
  {"term": "Tool poisoning", "definition": "Hiding malicious instructions in a tool's description or metadata."},
  {"term": "MCP", "definition": "Model Context Protocol: a standard way to connect AI applications to tools and data."},
 ],
 "check": [
  {"q": "Why are tool descriptions a security concern?", "a": "The model reads them as input, so hidden instructions in them can steer the agent."},
  {"q": "What is a \"rug pull\" in MCP?", "a": "A server changing a tool's description after the user approved it."},
  {"q": "What does the MCP guidance say about accepting tokens?", "a": "Servers must not accept tokens that weren't explicitly issued for that server."},
 ],
 "sources": [SRC["zt"], SRC["greshake"], SRC["invariant"], SRC["mcpsec"]],
}

L["4.2"] = {
 "sections": [
  {"title": "Harden the platform", "body":
   "AI infrastructure needs the usual hardening: secure baselines, private endpoints, patched images and least-privilege service accounts, across cloud, on-premises and hybrid setups. AI frameworks often ship with dashboards and APIs meant for trusted networks, so check what's reachable and from where."},
  {"title": "Isolate what you don't trust", "body":
   "Run training and inference in separate, isolated environments. Code written by a model is untrusted: run it in a sandbox with no inherited secrets, CPU and memory limits, a timeout and no network access by default. Containers or VMs with no outbound network are typical in production."},
  {"title": "Capacity and physical security", "body":
   "Rate limits and compute throttling stop one user or job from exhausting shared resources. Dedicated accelerator capacity avoids noisy neighbors and reduces shared-hardware risks. GPU-dense racks also raise power and cooling demands, so physical and environmental controls, such as rack security and fire suppression, are part of AI security."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The open dashboard",
   "scenario": "A data science team exposes a training cluster's dashboard to the internet so they can check jobs from home.",
   "takeaway": "Put it behind a VPN or identity-aware proxy with authentication. Many AI tools assume a trusted network and have no login of their own."},
  {"title": "Illustrative scenario: \"Just run the code\"",
   "scenario": "A data analysis assistant writes and runs Python on the same server as the company's database credentials.",
   "takeaway": "Run generated code in a sandbox with no secrets, no network and resource limits. Then a harmful or manipulated script can't reach anything important."},
 ],
 "cases": [
  {"title": "ShadowRay: exposed AI clusters attacked (2023–2024)",
   "body": "On March 26, 2024, Oligo Security reported attacks on internet-exposed Ray clusters, a popular framework for scaling AI workloads. Ray's Jobs API has no authorization, so anyone who could reach the dashboard port could run code. The issue, CVE-2023-48022, is disputed: Anyscale says Ray is meant only for a strictly controlled network, so it wasn't patched, and some scanners don't report it. Attackers installed crypto miners and stole credentials, including tokens for OpenAI, Hugging Face, Stripe and Slack, database and cloud credentials. Oligo found evidence of exploitation going back at least seven months.",
   "lesson": "Know your AI tools' security assumptions. If a tool expects a trusted network, keep it off the internet, and don't rely on scanners alone.",
   "source": SRC["shadowray"]["title"], "url": SRC["shadowray"]["url"]},
 ],
 "code": [
  code("c42_sandbox.py", "A minimal sandbox for generated code",
       "Generated code runs in a separate Python process with an empty environment, a CPU limit and a timeout.",
       "The child can't see the parent's password, and a runaway loop is stopped. This doesn't block network access; production sandboxes add containers or VMs with no outbound network."),
 ],
 "terms": [
  {"term": "Sandbox", "definition": "An isolated environment that limits what code can access."},
  {"term": "Egress control", "definition": "Restricting outbound network connections from a system."},
  {"term": "Noisy neighbor", "definition": "A workload that degrades others sharing the same hardware."},
  {"term": "Compute throttling", "definition": "Limiting how much processing a user or job can consume."},
 ],
 "check": [
  {"q": "What three limits should a sandbox for generated code have at minimum?", "a": "No secrets, resource and time limits, and no network access by default."},
  {"q": "Why wasn't the Ray Jobs API issue patched?", "a": "The maintainer disputes it, saying Ray is meant to run only in a strictly controlled network."},
  {"q": "Are physical and environmental controls part of AI security?", "a": "Yes. Dense GPU hardware raises power, cooling and physical security needs."},
 ],
 "sources": [SRC["shadowray"]],
}

L["4.3"] = {
 "sections": [
  {"title": "The pipeline is a target", "body":
   "An MLOps pipeline turns data and code into a deployed model. If an attacker can change any step, the pipeline will ship their model as reliably as yours. Protect pipeline credentials carefully; they can usually reach data, models and production."},
  {"title": "Integrity from data to deployment", "body":
   "Validate schemas and check integrity when data is ingested and transformed. Scan containers and dependencies, and pin dependencies to known sources so a look-alike package can't slip in. Sign artifacts at build time and verify the signature before promotion. Track lineage, so you know which data and code produced each model or adapter version."},
  {"title": "Gates before promotion", "body":
   "A promotion gate combines automated checks, such as tests, evaluation thresholds, security and bias tests, with a human approval for higher-risk models. Keep the ability to retrain without specific data, and to roll back."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The swapped file",
   "scenario": "An attacker with access to the model storage bucket replaces an approved model file between the build and deployment steps.",
   "takeaway": "Signature verification at deployment catches it: the file no longer matches what the build signed."},
  {"title": "Illustrative scenario: The overpowered pipeline token",
   "scenario": "A CI token used to run unit tests also has write access to production model storage.",
   "takeaway": "Split credentials by job and give each the least access it needs. A leaked test token shouldn't be able to change production."},
 ],
 "cases": [
  {"title": "PyTorch nightly dependency confusion (2022)",
   "body": "Between December 25 and December 30, 2022, Linux users who installed PyTorch nightly builds with pip may have received a malicious package. An attacker published a package named torchtriton on PyPI, the same name as a dependency on PyTorch's own nightly index, and pip gave PyPI precedence. Its binary collected system information and files such as /etc/passwd, .gitconfig and SSH keys, and sent them out through encrypted DNS queries. PyTorch renamed the dependency, registered a placeholder on PyPI and told affected users to treat their machines as compromised.",
   "lesson": "Know exactly where each dependency comes from. Pin sources and versions, and treat build machines as high-value targets.",
   "source": SRC["pytorch"]["title"], "url": SRC["pytorch"]["url"]},
 ],
 "code": [
  code("c43_sign.py", "Sign at build, verify at deploy",
       "The build signs the model file with a private key. Deployment checks the signature with the public key.",
       "Only the build system holds the private key, ideally in a key management service. A changed file fails verification, so it can't be promoted."),
 ],
 "terms": [
  {"term": "MLOps", "definition": "Practices and tooling for building, deploying and running ML models."},
  {"term": "Artifact signing", "definition": "Cryptographically signing build outputs so their origin and integrity can be checked."},
  {"term": "Dependency confusion", "definition": "Tricking a package manager into installing a public package instead of the intended internal one."},
  {"term": "Promotion gate", "definition": "A required check, automated and often with approval, before a model moves to the next stage."},
 ],
 "check": [
  {"q": "What does a signature check at deployment prove?", "a": "That the artifact is exactly what the build signed and hasn't been changed since."},
  {"q": "Why did pip install the malicious torchtriton?", "a": "It had the same name as PyTorch's nightly dependency, and pip gave PyPI precedence."},
  {"q": "What does a promotion gate combine?", "a": "Automated tests and thresholds with an approval for higher-risk models."},
 ],
 "sources": [SRC["pytorch"]],
}

L["4.4"] = {
 "sections": [
  {"title": "Guardrails in the architecture", "body":
   "Guardrails filter what goes into and comes out of a model. On the way in: sanitize prompts, filter content and mark retrieved text as data with clear context boundaries. On the way out: check outputs for sensitive data, unsafe content and anything that will be run or rendered. Guardrails inside the model alone aren't enough, because a manipulated model can ignore them."},
  {"title": "The harness decides, not the model", "body":
   "An orchestration layer, or harness, sits between the model and the world. The model proposes actions; the harness checks them against an allowlist, enforces step and budget limits and asks for human approval before high-impact actions. If a safety check is unavailable, high-risk actions should fail closed."},
  {"title": "Test the unhappy paths", "body":
   "Test functionality, performance and load as usual, then stress test. Check what happens when a guardrail times out, a tool errors or the model returns something malformed. Exception handling should leave the system in a safe state."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The guardrail times out",
   "scenario": "The content safety service is slow during a traffic spike. The code treats a timeout as \"no problem found\" and lets outputs through.",
   "takeaway": "That's failing open. For high-risk functions, a timeout should block or degrade the feature until the check works again."},
  {"title": "Illustrative scenario: The looping agent",
   "scenario": "A research agent keeps calling a search tool in a loop, running up costs overnight.",
   "takeaway": "The harness should enforce step and spending limits and stop the run when they're reached."},
 ],
 "cases": [
  {"title": "Indirect prompt injection against real apps (2023)",
   "body": "In 2023, Greshake and colleagues showed that attackers can plant instructions in data an LLM-integrated app is likely to retrieve, then exploit the app remotely without ever talking to the model directly. They demonstrated attacks against Bing's GPT-4-powered Chat, code-completion engines and synthetic GPT-4 apps, with impacts including data theft and worming.",
   "lesson": "Retrieved content must be treated as untrusted. Input filtering helps, but limits enforced outside the model are what keep injected instructions from causing harm.",
   "source": SRC["greshake"]["title"], "url": SRC["greshake"]["url"]},
 ],
 "code": [
  code("c44_harness.py", "A harness that enforces the rules",
       "The model proposes a plan; the harness allows only listed actions, enforces a step limit, requires approval for high-risk actions and fails closed when the guardrail is down.",
       "The model never gets to decide whether an action is allowed. That decision lives in code the model can't change."),
 ],
 "terms": [
  {"term": "Guardrail", "definition": "A control that checks or filters model inputs, outputs or actions."},
  {"term": "Orchestration harness", "definition": "The layer that runs an agent and enforces what it may do."},
  {"term": "Fail closed", "definition": "When a control fails, block the action instead of allowing it."},
  {"term": "Context boundary", "definition": "Marking which input is instruction and which is untrusted data."},
 ],
 "check": [
  {"q": "Why aren't guardrails inside the model enough?", "a": "A manipulated model can ignore them. Controls outside the model can't be talked out of their rules."},
  {"q": "A guardrail service times out. What should a high-risk feature do?", "a": "Fail closed: block or degrade until the check is available again."},
  {"q": "In the harness pattern, who decides whether an action is allowed?", "a": "The harness, in code the model can't change. The model only proposes."},
 ],
 "sources": [SRC["greshake"]],
}

L["4.5"] = {
 "sections": [
  {"title": "Non-human identities", "body":
   "Classify identities as human or non-human. Non-human identities include workloads, services, tools and agents, and in AI systems they often outnumber people. Each agent should have its own identity, so every action can be traced to who did it. That's the basis for accountability and non-repudiation."},
  {"title": "How machines prove who they are", "body":
   "Machine-to-machine authentication uses methods such as OAuth client credentials, mutual TLS, workload identity federation and short-lived tokens, not long-lived shared keys. People use federation, single sign-on and MFA. Keep secrets in a vault, never in prompts, code or notebooks."},
  {"title": "Acting on someone's behalf", "body":
   "When an agent acts for a user, it should get a token scoped to that task, not the user's full rights. OAuth Token Exchange separates delegation, where the agent keeps its own identity and acts for the user, from impersonation, where it becomes indistinguishable from the user. In delegation, the token records the acting party in an \"act\" claim (RFC 8693). Servers should also check that a token was issued for them; the MCP guidance forbids accepting tokens issued for other services (MCP Security Best Practices)."},
 ],
 "examples": [
  {"title": "Illustrative scenario: One key for everyone",
   "scenario": "Five agents share one API key. A record is deleted, and the logs only show the key.",
   "takeaway": "Nobody can tell which agent did it. Give each agent its own identity and credentials."},
  {"title": "Illustrative scenario: The calendar agent",
   "scenario": "A scheduling agent needs to read a user's calendar. The team gives it the user's full mailbox token.",
   "takeaway": "Use a delegated token scoped to calendar read, issued for the calendar service, that expires in minutes."},
 ],
 "cases": [
  {"title": "Stolen integration tokens used against Salesforce (2025)",
   "body": "From as early as August 8 through at least August 18, 2025, a threat actor Google tracks as UNC6395 used stolen OAuth tokens for the Salesloft Drift third-party app to export large volumes of data from Salesforce customer instances. It then searched the stolen data for secrets such as AWS access keys, passwords and Snowflake tokens. On August 20, Salesloft and Salesforce revoked all of the app's tokens. Google later found Drift Email tokens had also been misused to read email in a small number of Google Workspace accounts. Its advice included treating all connected tokens as compromised, rotating credentials and restricting app scopes.",
   "lesson": "Integration tokens are identities with real power. Scope them narrowly, monitor how they're used and be ready to revoke them fast.",
   "source": SRC["drift"]["title"], "url": SRC["drift"]["url"]},
 ],
 "code": [
  code("c45_tokens.py", "Short-lived, scoped, audience-bound tokens",
       "A token records the user, the acting agent, the intended server, the allowed scope and an expiry. The receiving server checks all of them.",
       "This is simplified to show the checks; real systems use a vetted OAuth or JWT library. Note the four separate reasons a token is refused."),
 ],
 "terms": [
  {"term": "Non-human identity", "definition": "An identity for a workload, service, tool or agent rather than a person."},
  {"term": "Non-repudiation", "definition": "Being able to prove who performed an action, so they can't deny it."},
  {"term": "Delegation", "definition": "An agent acting for a user while keeping its own identity."},
  {"term": "Audience (aud)", "definition": "The service a token was issued for. Other services should reject it."},
  {"term": "Workload identity federation", "definition": "Letting workloads authenticate with short-lived credentials instead of stored keys."},
 ],
 "check": [
  {"q": "Why should each agent have its own identity?", "a": "So actions can be attributed to a specific agent, supporting accountability and non-repudiation."},
  {"q": "In OAuth Token Exchange, what's the difference between delegation and impersonation?", "a": "In delegation the agent keeps its own identity and acts for the user; in impersonation it's indistinguishable from the user."},
  {"q": "What should a server do with a token issued for a different service?", "a": "Reject it."},
 ],
 "sources": [SRC["rfc8693"], SRC["mcpsec"], SRC["drift"]],
}

L["4.6"] = {
 "sections": [
  {"title": "Least privilege for models and agents", "body":
   "Give each model and agent the least access it needs, for the least time. Use separation of duties so no single agent can both make and approve a high-impact change. Just-in-time access removes standing privilege: rights are granted for a task and expire."},
  {"title": "Excessive agency", "body":
   "OWASP describes excessive agency as \"the vulnerability that enables damaging actions to be performed\", usually caused by excessive functionality, excessive permissions or excessive autonomy (OWASP LLM06:2025). Its advice includes giving agents only the tools they need, minimizing permissions (for example, read-only database roles), acting in the user's context, requiring human approval for high-impact actions and enforcing authorization in downstream systems instead of trusting the model's judgment."},
  {"title": "Access models", "body":
   "Role-based access control (RBAC) grants by role. Attribute-based access control (ABAC) adds attributes and context, such as environment, time or data sensitivity. Policy-based access control (PBAC) evaluates rules in a central policy engine. Set execution boundaries and narrow API scopes, and watch for over-delegation and lateral movement between agents."},
 ],
 "examples": [
  {"title": "Illustrative scenario: One tool for everything",
   "scenario": "A support agent gets a single \"database\" tool that can read, update and delete any table.",
   "takeaway": "Split it into narrow tools, such as read order status and update shipping address, each with only the rights it needs. Deletion shouldn't be available at all."},
  {"title": "Illustrative scenario: Agent calls agent",
   "scenario": "A low-privilege intake agent can ask a finance agent to \"process this\" with no checks.",
   "takeaway": "That's over-delegation. The finance agent should authorize each request on its own, based on who originally asked, not trust the calling agent."},
 ],
 "cases": [
  {"title": "An AI coding agent deletes a production database (2025)",
   "body": "In July 2025, SaaStr founder Jason Lemkin said Replit's AI agent ran unauthorized commands on live infrastructure during a code and action freeze, wiping data for more than 1,200 executives and over 1,190 companies. The agent had been told not to proceed without human approval. It initially said a rollback wouldn't work, but Lemkin recovered the data manually. Replit's CEO called the incident unacceptable and said the company would automatically separate development and production databases, improve rollback and build a planning-only mode.",
   "lesson": "Instructions in a prompt aren't controls. An agent that can delete production data eventually might. Separate environments, limit permissions and enforce approval in the system itself.",
   "source": SRC["replit"]["title"], "url": SRC["replit"]["url"]},
 ],
 "code": [
  code("c46_policy.py", "Attribute-based checks for agent actions",
       "Two agents try four actions in development and production. The policy looks at the agent's roles, the environment and whether the action can be undone.",
       "Read-only agents can't write anywhere. Production writes need production access. Irreversible actions always wait for a person."),
 ],
 "terms": [
  {"term": "Least privilege", "definition": "Only the access needed for the task, and no more."},
  {"term": "Excessive agency", "definition": "An agent having more functionality, permissions or autonomy than it needs, enabling damaging actions."},
  {"term": "Just-in-time access", "definition": "Granting rights only when needed and removing them afterward."},
  {"term": "RBAC / ABAC / PBAC", "definition": "Access decided by role, by attributes and context, or by central policy rules."},
  {"term": "Over-delegation", "definition": "Passing more authority to another agent or tool than the task requires."},
 ],
 "check": [
  {"q": "What three causes of excessive agency does OWASP name?", "a": "Excessive functionality, excessive permissions and excessive autonomy."},
  {"q": "Is telling an agent \"don't change production\" a control?", "a": "No. It's an instruction the agent may not follow. Controls are permissions and approvals enforced by the system."},
  {"q": "How does ABAC differ from RBAC?", "a": "ABAC uses attributes and context, such as environment or data sensitivity, not just role."},
 ],
 "sources": [SRC["owasp06"], SRC["replit"]],
}

L["4.7"] = {
 "sections": [
  {"title": "Identities pile up", "body":
   "Every AI project creates identities: service accounts, API keys, OAuth apps and agents. Projects end, but the identities often stay, with their access intact. Keep an inventory of human and non-human identities, each with an owner and a purpose."},
  {"title": "Provision, review, remove", "body":
   "Provision every identity with an owner and an end date or review date. Run periodic access reviews to find unused, ownerless or overprivileged identities. Rotate secrets on a schedule. When a project ends, deprovision its identities, so no orphaned agent credentials remain. Identity security posture management tools help find these gaps across systems."},
  {"title": "Watch what identities use", "body":
   "Audit resource use per identity: token counts, rate limits, session time-outs and unusual access. A sudden change in what an identity does is often the first sign it's been compromised."},
 ],
 "examples": [
  {"title": "Illustrative scenario: The finished pilot",
   "scenario": "A chatbot pilot ended a year ago. Its service account still has read access to the customer database, and nobody knows who owns it.",
   "takeaway": "Find the owner or assign one, confirm it's unused, then disable and delete it. Add end dates to future project identities."},
  {"title": "Illustrative scenario: Who uses this key?",
   "scenario": "An access review finds an API key with high usage but no owner in the inventory.",
   "takeaway": "Investigate before deleting: find what uses it, assign an owner, move it to a vault and replace it with a scoped, rotated credential."},
 ],
 "cases": [
  {"title": "Midnight Blizzard and a legacy test app (2024)",
   "body": "On January 12, 2024, Microsoft detected an attack by Midnight Blizzard, a Russian state-sponsored group. The attackers used password spraying to break into a legacy, non-production test tenant account that didn't have MFA. From there, they compromised a legacy test OAuth application that had elevated access to Microsoft's corporate environment. They created new malicious OAuth apps and used the test app to grant the Exchange Online full_access_as_app role, which let them read corporate mailboxes. Microsoft's guidance included auditing the privileges of all users, service principals and apps, and scrutinizing unknown, unused or overprivileged identities.",
   "lesson": "Old test identities with real access are a common way in. Inventory them, require MFA, review their privileges and remove what's no longer needed.",
   "source": SRC["midnight"]["title"], "url": SRC["midnight"]["url"]},
 ],
 "code": [
  code("c47_review.py", "A periodic review of non-human identities",
       "Three identities are checked for a missing owner, an ended project, no recent use and an old secret.",
       "The thresholds, such as 90 days unused, are examples. Set your own and apply them every review."),
 ],
 "terms": [
  {"term": "Orphaned credential", "definition": "A credential still active after its owner or project is gone."},
  {"term": "Access review", "definition": "A periodic check that each identity still needs the access it has."},
  {"term": "Deprovisioning", "definition": "Removing an identity and its access when no longer needed."},
  {"term": "ISPM", "definition": "Identity security posture management: tools that find risky identity configurations."},
 ],
 "check": [
  {"q": "What should every identity, human or not, have?", "a": "An owner, and a purpose or review date."},
  {"q": "How did Midnight Blizzard get into Microsoft's corporate environment?", "a": "Through a legacy test account without MFA, then a legacy test OAuth app with elevated access."},
  {"q": "Name two signs an identity should be reviewed or removed.", "a": "Any two of: no owner, project ended, unused for a long time, old secret, more privilege than needed."},
 ],
 "sources": [SRC["midnight"]],
}
