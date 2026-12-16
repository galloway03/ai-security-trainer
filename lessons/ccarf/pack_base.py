"""CCAR-F v1.2 pack foundation: exam details, domains, task statements and scenarios.

Source: Claude Certified Architect – Foundations Exam Guide, Version 1.2 (Anthropic, effective December 2026).
Task statement names follow the guide's published outline. Scenario descriptions are paraphrased, not copied.
No ISC2 content belongs in this pack.
"""
GUIDE = {"id": "ccarf-guide-v1.2", "title": "Claude Certified Architect – Foundations Exam Guide, Version 1.2",
         "authors": "Anthropic", "publisher": "Anthropic (Claude Certification Program)", "date": "2026-12"}

EXAM = {"itemCount": 60, "timeLimitMinutes": 120, "allowBack": True, "allowFlag": True, "passingPercent": None,
        "notes": "60 scenario-based multiple-choice items in 120 minutes. 4 scenarios are drawn at random from a bank of 6. "
                 "Pass mark: scaled score of 720 on a 100–1,000 scale; the score report also shows percent correct by domain. "
                 "The guide doesn't say whether you can return to earlier items, so practice exams here let you."}

DOMAINS = [
 {"id": "D1", "name": "Agentic Architecture & Orchestration", "weight": 27, "subdomains": [
   {"id": "1.1", "name": "Design and implement agentic loops for autonomous task execution"},
   {"id": "1.2", "name": "Orchestrate multi-agent systems with coordinator-subagent patterns"},
   {"id": "1.3", "name": "Configure subagent invocation, context passing, and spawning"},
   {"id": "1.4", "name": "Implement multi-step workflows with enforcement and handoff patterns"},
   {"id": "1.5", "name": "Apply Agent SDK hooks for tool call interception and data normalization"},
   {"id": "1.6", "name": "Design task decomposition strategies for complex workflows"},
   {"id": "1.7", "name": "Manage session state, resumption, and forking"}]},
 {"id": "D2", "name": "Tool Design & MCP Integration", "weight": 18, "subdomains": [
   {"id": "2.1", "name": "Design effective tool interfaces with clear descriptions and boundaries"},
   {"id": "2.2", "name": "Implement structured error responses for MCP tools"},
   {"id": "2.3", "name": "Distribute tools appropriately across agents and configure tool choice"},
   {"id": "2.4", "name": "Integrate MCP servers into Claude Code and agent workflows"},
   {"id": "2.5", "name": "Select and apply built-in tools (Read, Write, Edit, Bash, Grep, Glob) effectively"}]},
 {"id": "D3", "name": "Claude Code Configuration & Workflows", "weight": 20, "subdomains": [
   {"id": "3.1", "name": "Configure CLAUDE.md files with appropriate hierarchy, scoping, and modular organization"},
   {"id": "3.2", "name": "Create and configure custom slash commands and skills"},
   {"id": "3.3", "name": "Apply path-specific rules for conditional convention loading"},
   {"id": "3.4", "name": "Determine when to use plan mode vs direct execution"},
   {"id": "3.5", "name": "Apply iterative refinement techniques for progressive improvement"},
   {"id": "3.6", "name": "Integrate Claude Code into CI/CD pipelines"}]},
 {"id": "D4", "name": "Prompt Engineering & Structured Output", "weight": 20, "subdomains": [
   {"id": "4.1", "name": "Design prompts with explicit criteria to improve precision and reduce false positives"},
   {"id": "4.2", "name": "Apply few-shot prompting to improve output consistency and quality"},
   {"id": "4.3", "name": "Enforce structured output using tool use and JSON schemas"},
   {"id": "4.4", "name": "Implement validation, retry, and feedback loops for extraction quality"},
   {"id": "4.5", "name": "Design efficient batch processing strategies"},
   {"id": "4.6", "name": "Design multi-instance and multi-pass review architectures"}]},
 {"id": "D5", "name": "Context Management & Reliability", "weight": 15, "subdomains": [
   {"id": "5.1", "name": "Manage conversation context to preserve critical information across long interactions"},
   {"id": "5.2", "name": "Design effective escalation and ambiguity resolution patterns"},
   {"id": "5.3", "name": "Implement error propagation strategies across multi-agent systems"},
   {"id": "5.4", "name": "Manage context effectively in large codebase exploration"},
   {"id": "5.5", "name": "Design human review workflows and confidence calibration"},
   {"id": "5.6", "name": "Preserve information provenance and handle uncertainty in multi-source synthesis"}]},
]

# Paraphrased from guide section 5. "domains" lists the guide's primary domains for each scenario.
SCENARIOS = [
 {"id": "s1", "title": "Customer support resolution agent", "domains": ["D1", "D2", "D5"],
  "text": "An Agent SDK support agent resolves ambiguous requests such as returns, billing disputes and account problems. It reaches backend systems through custom MCP tools (get_customer, lookup_order, process_refund, escalate_to_human). The goal is at least 80% first-contact resolution while escalating when it should."},
 {"id": "s2", "title": "Code generation with Claude Code", "domains": ["D3", "D5"],
  "text": "A team uses Claude Code for generating, refactoring, debugging and documenting code. You're fitting it into the team's workflow with custom slash commands and CLAUDE.md configuration, and deciding when to plan first versus execute directly."},
 {"id": "s3", "title": "Multi-agent research system", "domains": ["D1", "D2", "D5"],
  "text": "An Agent SDK coordinator delegates to specialized subagents for web search, document analysis, synthesis and report writing. The system researches a topic and produces a thorough report with citations."},
 {"id": "s4", "title": "Developer productivity tools", "domains": ["D2", "D3", "D1"],
  "text": "An Agent SDK agent helps engineers explore unfamiliar or legacy code, generate boilerplate and automate repetitive work, using the built-in tools (Read, Write, Bash, Grep, Glob) plus MCP servers."},
 {"id": "s5", "title": "Claude Code in CI/CD", "domains": ["D3", "D4"],
  "text": "Claude Code runs inside a CI/CD pipeline to review code, generate tests and comment on pull requests. Prompts must give actionable feedback with few false positives."},
 {"id": "s6", "title": "Structured data extraction", "domains": ["D4", "D5"],
  "text": "A Claude system pulls information out of unstructured documents, validates it against JSON schemas, handles edge cases gracefully and feeds downstream systems, while keeping accuracy high."},
]
