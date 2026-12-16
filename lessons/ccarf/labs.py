"""CCAR-F labs. Built from the exam guide's preparation exercises (section 8) and
"How to Prepare" list (section 7), reworded. No guide text is copied.

Starter code runs offline with a stand-in for Claude, so no API key is needed.
Its output below comes from running it (see runner.code).
"""
from runner import code

DOCS = {
    "loop": {"title": "Claude Agent SDK docs: How the agent loop works", "url": "https://code.claude.com/docs/en/agent-sdk/agent-loop.md"},
    "hooks": {"title": "Claude Agent SDK docs: Intercept and control agent behavior with hooks", "url": "https://code.claude.com/docs/en/agent-sdk/hooks"},
    "subagents": {"title": "Claude Agent SDK docs: Subagents in the SDK", "url": "https://code.claude.com/docs/en/agent-sdk/subagents"},
    "sessions": {"title": "Claude Agent SDK docs: Work with sessions", "url": "https://code.claude.com/docs/en/agent-sdk/sessions"},
    "memory": {"title": "Claude Code docs: How Claude remembers your project (CLAUDE.md and .claude/rules/)", "url": "https://code.claude.com/docs/en/memory.md"},
    "skills": {"title": "Claude Code docs: Skills", "url": "https://code.claude.com/docs/en/skills.md"},
    "mcp": {"title": "Claude Code docs: Connect Claude Code to tools via MCP", "url": "https://code.claude.com/docs/en/mcp"},
    "tooluse": {"title": "Claude API docs: How to implement tool use", "url": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use"},
    "batch": {"title": "Claude API docs: Batch processing", "url": "https://platform.claude.com/docs/en/build-with-claude/batch-processing"},
    "research": {"title": "Anthropic Engineering: How we built our multi-agent research system", "url": "https://www.anthropic.com/engineering/multi-agent-research-system"},
}

NEEDS_ACCOUNT = ("The starter code runs on its own with a stand-in for Claude, so you can practice the logic "
                 "without an API key. Doing the full lab with real Claude needs a Claude account or API key, "
                 "which may cost money.")

def steps(prefix, texts):
    return [{"id": f"{prefix}{i}", "text": t} for i, t in enumerate(texts, start=1)]

LABS = [
 {"id": "lab1", "kind": "Lab 1 · Domains 1, 2, 5",
  "title": "Build a support agent that uses tools and knows when to escalate",
  "goal": "Practice the agent loop, clear tool descriptions, structured tool errors, and rules enforced in code.",
  "subdomains": ["1.1", "1.4", "1.5", "2.1", "2.2", "5.2"],
  "steps": steps("l1s", [
    "Write 3 or 4 tools (for example get_customer, lookup_order, process_refund, escalate_to_human). Give two of them similar jobs, then write descriptions sharp enough that Claude can tell them apart: what each does, what it needs, and when not to use it.",
    "Write the loop: send the request, read stop_reason, run the tools when it is \"tool_use\", add the results to the conversation, and stop when it is \"end_turn\".",
    "Make every tool error structured: a category (transient, validation, permission or business), an isRetryable flag, and a plain message. Check the agent retries transient errors and explains the others to the customer.",
    "Add a check in code that runs before each tool call (like a PreToolUse hook). Block refunds until the customer is verified, and send refunds over a limit to a human instead.",
    "Send a message with two or three problems at once. Check the agent splits them up, handles each one, and replies with one combined answer.",
  ]),
  "note": NEEDS_ACCOUNT,
  "code": [code("lab1_agent_loop.py", "Starter: the loop, the gate and the errors",
                "A scripted stand-in plays Claude. It tries a refund before verifying the customer; the gate blocks it with a structured error, then the refund goes through after verification. The last line shows the same gate stopping a large refund.")],
  "sources": [DOCS["loop"], DOCS["hooks"], DOCS["tooluse"]]},

 {"id": "lab2", "kind": "Lab 2 · Domains 3, 2",
  "title": "Set up Claude Code for a team",
  "goal": "Practice the CLAUDE.md hierarchy, path-specific rules, project skills, MCP server setup, and choosing plan mode.",
  "subdomains": ["3.1", "3.2", "3.3", "3.4", "2.4"],
  "steps": steps("l2s", [
    "Write a project CLAUDE.md (committed to the repo) with the team's coding and testing standards. Put a personal preference in CLAUDE.local.md or ~/.claude/CLAUDE.md and confirm it doesn't reach teammates.",
    "Add files in .claude/rules/ with a paths list in the frontmatter, for example one for src/api/**/* and one for **/*.test.*. Open matching and non-matching files and check each rule loads only when it should.",
    "Make a project skill in .claude/skills/<name>/SKILL.md with context: fork and an allowed-tools list. Run it and confirm its work stays out of your main conversation.",
    "Add a shared MCP server to .mcp.json that reads its token with ${VAR} instead of a pasted secret. Add a personal test server at user scope (stored in ~/.claude.json). Check both show up in /mcp.",
    "Try three tasks with and without plan mode: a one-file bug fix, a library migration across many files, and a new feature that could be built several ways. Note where planning first helped.",
  ]),
  "note": NEEDS_ACCOUNT + " The helper below only predicts which rule files apply; it doesn't run Claude Code.",
  "code": [code("lab2_rules.py", "Helper: which rules apply to which file?",
                "Use it to predict results before step 2, then compare with what Claude Code actually loads.")],
  "sources": [DOCS["memory"], DOCS["skills"], DOCS["mcp"]]},

 {"id": "lab3", "kind": "Lab 3 · Domains 4, 5",
  "title": "Build a structured data extraction pipeline",
  "goal": "Practice JSON schemas, tool use for structured output, validation with retries, batches, and routing doubtful results to people.",
  "subdomains": ["4.2", "4.3", "4.4", "4.5", "5.5"],
  "steps": steps("l3s", [
    "Write an extraction tool whose schema has required fields, optional fields, an enum with an \"other\" value plus a detail field, and nullable fields. Feed it documents with missing facts and check it returns null instead of inventing values.",
    "Validate each result. When it fails, ask again with the document, the failed output and the exact error. Keep a list of which failures a retry fixes (format mistakes) and which it can't (the fact isn't in the document).",
    "Add a few examples to the prompt that show different document layouts (a table versus a paragraph, say). Check whether results improve on unusual layouts.",
    "Plan a batch of 100 documents with the Message Batches API. Match results by custom_id, resend only the failures (splitting any that were too big), and work out whether the whole run fits your deadline.",
    "Ask for a confidence score per field. Send low-confidence results to a person, then compare accuracy by document type and by field to check the scores mean something.",
  ]),
  "note": NEEDS_ACCOUNT + " Batches finish within 24 hours (most within an hour, per the docs), so they suit work that can wait.",
  "code": [code("lab3_extract.py", "Starter: validate and retry",
                "The first answer misreads a line item, so the totals don't add up. The retry sends the exact error and gets a valid result. The PO number stays null because the document has none."),
           code("lab3_batch.py", "Helper: handle batch failures by custom_id",
                "Results come back in any order. Match them by custom_id and resend only what failed, splitting oversized documents first.")],
  "sources": [DOCS["tooluse"], DOCS["batch"]]},

 {"id": "lab4", "kind": "Lab 4 · Domains 1, 2, 5",
  "title": "Design and debug a multi-agent research pipeline",
  "goal": "Practice coordinating subagents, passing context on purpose, reporting errors upward, and keeping sources attached to claims.",
  "subdomains": ["1.2", "1.3", "5.3", "5.6"],
  "steps": steps("l4s", [
    "Build a coordinator with at least two subagents (for example web search and document analysis). Allow the subagent tool in the coordinator's allowedTools. Put everything each subagent needs into its prompt, because subagents don't see the coordinator's conversation.",
    "Have the coordinator start several subagents in one response so they run in parallel. Time it against running them one after another.",
    "Make subagents return findings as data: the claim, a short evidence quote, the source and its date. Check the final report keeps each claim tied to its source.",
    "Make one subagent time out. Check the coordinator gets a structured error (what failed, what was tried, any partial results), carries on, and lists the gap in the report.",
    "Give it two good sources that disagree on a number. Check the report shows both, with sources and dates, and separates settled findings from disputed ones.",
  ]),
  "note": NEEDS_ACCOUNT + " The guide names the subagent tool \"Task\". Since Claude Code v2.1.63 it is called \"Agent\" (some SDK messages still say \"Task\"), so use \"Agent\" in allowedTools with current versions.",
  "code": [code("lab4_coordinator.py", "Starter: partial results, gaps and conflicts",
                "One subagent times out and two sources disagree. The coordinator keeps what it has, lists the gap, and keeps both numbers with their sources.")],
  "sources": [DOCS["subagents"], DOCS["research"]]},

 {"id": "prep", "kind": "Prep checklist",
  "title": "Hands-on practice the guide recommends",
  "goal": "A checklist of practice areas from the guide's \"How to Prepare\" section, in our own words. Tick them off as you go.",
  "subdomains": ["1.1", "1.3", "1.7", "2.2", "3.1", "4.2", "4.4", "4.6", "5.1", "5.2", "5.5"],
  "steps": steps("p", [
    "Build an agent with the Claude Agent SDK: a full loop with tools, error handling and sessions. Spawn subagents and pass context to them on purpose.",
    "Set up Claude Code on a real project: a CLAUDE.md hierarchy, path rules in .claude/rules/, a skill with context: fork and allowed-tools, and at least one MCP server.",
    "Design MCP tools: descriptions that separate look-alike tools, structured errors with a category and a retry flag, and tests with vague requests to see which tool gets picked.",
    "Build an extraction pipeline: tool use with a JSON schema, validation with retries, optional and nullable fields, and a batch run with the Message Batches API.",
    "Practice prompts: few-shot examples for unclear cases, explicit review criteria to cut false alarms, and splitting a big code review into several passes.",
    "Practice managing context: pull key facts out of long tool output, keep a scratchpad file in long sessions, and hand work to subagents to stay within limits.",
    "Review escalation: when to hand off (no policy covers it, the customer asks, or the agent is stuck) versus solve it, and route low-confidence results to people.",
  ]),
  "note": "Source: the CCAR-F exam guide v1.2, section 7, reworded."},
]
