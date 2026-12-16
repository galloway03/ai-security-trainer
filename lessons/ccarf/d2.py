"""CCAR-F Domain 2 lessons: Tool Design & MCP Integration (18%). Checked against the docs in sources.py."""
from sources import S, GUIDE_REF
G = [GUIDE_REF]
L = {}

L["2.1"] = {
 "summary": "Claude picks tools by reading their names and descriptions. Vague or overlapping descriptions cause wrong picks.",
 "points": [
  "A good description says what the tool does, what input it expects (with an example), what it returns, and when to use a similar tool instead.",
  "Two tools with near-identical descriptions (analyze_content and analyze_document, say) get mixed up. Rename them and sharpen the wording.",
  "A do-everything tool is better split into tools with clear jobs, such as extract_data_points, summarize_content and verify_claim_against_source.",
  "Words in the system prompt can pull Claude toward a tool. \"Always analyze the document first\" may send every request to analyze_document.",
 ],
 "traps": [
  "Adding few-shot examples or a routing layer before fixing a one-line description. Start with the description.",
  "Blaming the model for a wrong pick when the system prompt keeps naming the wrong tool.",
 ],
 "tip": "When Claude keeps choosing the wrong one of two similar tools, the first fix is almost always clearer names and descriptions.",
 "references": G,
 "sections": [{"title": "What a description must cover",
   "body": "Think of the description as the only documentation Claude gets. Say what the tool is for, what it is not for, what the input looks like, edge cases, and what comes back. If two tools overlap, each description should point to the other: \"For web pages, use extract_web_results instead.\""}],
 "examples": [{"title": "Two lookup tools",
   "scenario": "get_customer says \"Retrieves customer information\". lookup_order says \"Retrieves order details\". Asked \"where's my order?\", the agent often calls get_customer first. After both descriptions list their inputs (email or customer ID versus order number), example questions, and when to use the other one, the wrong first calls stop.",
   "takeaway": "Descriptions are how Claude tells tools apart."}],
 "terms": [{"term": "Tool description", "definition": "The text in a tool definition that tells Claude what the tool does and when to use it."}],
 "check": [{"q": "Two tools keep getting confused. What should you try first?", "a": "Rewrite both descriptions so they state inputs, outputs and when to use the other tool; rename them if the names overlap."}],
 "sources": [S["tooluse"]],
}

L["2.2"] = {
 "summary": "When a tool fails, say how it failed. A structured error lets the agent decide whether to retry, ask, explain or escalate.",
 "points": [
  "In MCP, a tool reports a failure inside its result with isError: true, so the model can see it and recover. Protocol errors are a separate kind.",
  "Useful fields: a category (transient, validation, business, permission), an isRetryable flag, and a plain explanation the agent can pass on.",
  "\"Operation failed\" for everything leaves the agent guessing. It may retry a policy refusal forever or give up on a timeout.",
  "An empty result is not an error. \"No orders found\" is a successful answer; \"database timed out\" is a failure.",
 ],
 "traps": [
  "Returning an empty list when the service timed out. The agent thinks there's nothing to find.",
  "Marking a business-rule refusal as retryable. Retrying can't change the policy.",
 ],
 "tip": "Ask two questions about any failure: will trying again help, and what should the customer be told?",
 "references": G,
 "sections": [{"title": "Handle it locally, pass up the rest",
   "body": "A subagent can retry a brief timeout itself. Only errors it can't fix should go up to the coordinator, together with what it tried and any partial results. That keeps the coordinator's context clean and gives it what it needs to choose a next step."}],
 "examples": [{"title": "The refund that kept retrying",
   "scenario": "A refund tool returns \"Error\" when an order is past the 30-day window. The agent retries three times, then tells the customer the system is down. With errorCategory \"business\", isRetryable false and a short reason, the agent explains the policy right away.",
   "takeaway": "Structure lets the agent respond correctly to each kind of failure."}],
 "terms": [{"term": "isError", "definition": "The MCP flag in a tool result that marks the call as failed, so the model sees the failure."},
           {"term": "Retryable error", "definition": "A failure that might succeed if tried again, such as a timeout."}],
 "check": [{"q": "A search returns zero matches. Is that an error?", "a": "No. It's a valid empty result. Report it as success with no matches."}],
 "sources": [S["mcp_tools"]],
}

L["2.3"] = {
 "summary": "Give each agent only the tools its job needs. Use tool_choice to control whether, and which, tool must be called.",
 "points": [
  "More tools means harder choices. An agent with 18 tools picks worse than one with 4 or 5 well-chosen tools.",
  "Agents misuse tools outside their role, such as a synthesis agent running its own web searches. Scope tool lists by role.",
  "A narrow tool beats a broad one: load_document that checks URLs is safer than a general fetch_url.",
  "tool_choice: \"auto\" lets Claude decide; \"any\" requires some tool; {\"type\": \"tool\", \"name\": ...} forces one tool; \"none\" blocks tools.",
 ],
 "traps": [
  "Giving every subagent every tool \"just in case\".",
  "Assuming forced tool choice works everywhere. Current docs say several newer models return an error for \"any\" or a named tool, and manual extended thinking doesn't allow them either.",
 ],
 "tip": "The guide teaches \"any\" to guarantee a tool call and a named tool to force a first step. Learn those for the exam, and know that current docs point to \"auto\" plus strict tools on models that reject forcing.",
 "references": G,
 "sections": [{"title": "Guide versus current docs on forcing tools",
   "body": "The guide says to set tool_choice \"any\" so Claude must call a tool, or name a tool to make it run first (for example extract_metadata before enrichment). The API docs still list those options. They also say Claude Fable 5.2, Mythos 5.2, Opus 5.5, Sonnet 5.5 and some others return a 400 error for \"any\" or a named tool, and that manual extended thinking rejects them too. For those cases the docs suggest \"auto\" with strict tool use for schema-valid inputs, or structured outputs for a fixed JSON reply.",
   "bullets": ["auto: default when tools are provided.", "any: must call one of the tools.", "tool: must call the named tool.", "none: no tools."]}],
 "examples": [{"title": "A synthesis agent that searched",
   "scenario": "The synthesis subagent was given the web search tool. It started running its own searches, duplicating work and adding unchecked sources. Removing search and giving it a narrow verify_fact tool for quick checks fixed both problems; bigger research gaps go back to the coordinator.",
   "takeaway": "Scope tools by role, with small exceptions for frequent needs."}],
 "terms": [{"term": "tool_choice", "definition": "API setting that controls whether Claude may, must, or must not call tools, or must call a specific one."}],
 "check": [{"q": "What does tool_choice \"any\" do?", "a": "Claude must call one of the provided tools, but it chooses which. Some current models don't accept it."}],
 "sources": [S["tooluse"], S["strict"], S["subagents"]],
}

L["2.4"] = {
 "summary": "Put shared MCP servers in the project's .mcp.json and personal ones at user scope. Never paste secrets into shared config.",
 "points": [
  "Project scope: .mcp.json in the repo root, shared through version control. User scope: stored in ~/.claude.json, for all your projects, not shared.",
  "Use ${VAR} (or ${VAR:-default}) in .mcp.json so tokens come from each person's environment.",
  "Tools from all connected servers are available together. If one name is in several scopes, local beats project, which beats user.",
  "MCP resources expose catalogs (schemas, doc trees, issue lists) so the agent can see what exists without exploratory calls.",
 ],
 "traps": [
  "Committing a token in .mcp.json.",
  "Building a custom server for a standard service (such as Jira) when a maintained community server already exists.",
 ],
 "tip": "Shared with the team: .mcp.json. Just for me: user scope.",
 "references": G,
 "sections": [{"title": "Making MCP tools win over built-ins",
   "body": "If an MCP tool's description is thin, Claude may fall back to built-in tools like grep because it knows them well. Describe what the MCP tool can do that the built-in can't (for example, searching across linked tickets) and what it returns.\n\nClaude Code also asks for approval before using project-scoped servers from .mcp.json in interactive sessions, as a safety check."}],
 "examples": [{"title": "One server, two people, two tokens",
   "scenario": "A team commits .mcp.json with \"Authorization\": \"Bearer ${GITHUB_TOKEN}\". Each developer sets GITHUB_TOKEN locally. One developer also adds an experimental server at user scope; only they see it.",
   "takeaway": "Shared config, personal secrets, personal experiments."}],
 "terms": [{"term": ".mcp.json", "definition": "Project-scoped MCP server config at the repo root, meant to be committed."},
           {"term": "MCP resource", "definition": "Content a server exposes for reading, such as a schema or document list, rather than an action."}],
 "check": [{"q": "Where should a personal, experimental MCP server go?", "a": "User scope (stored in ~/.claude.json), not the project's .mcp.json."}],
 "sources": [S["cc_mcp"]],
}

L["2.5"] = {
 "summary": "Search contents with Grep, find files by name with Glob, read with Read, make small changes with Edit, and rewrite whole files with Write.",
 "points": [
  "Grep searches inside files: callers of a function, an error message, an import.",
  "Glob finds files by path pattern, such as **/*.test.tsx.",
  "Edit swaps one exact, unique piece of text. If that text appears more than once, add surrounding context, use replace_all, or fall back to Read then Write.",
  "Explore step by step: Grep for entry points, Read the files that matter, follow imports. Don't read everything up front.",
 ],
 "traps": [
  "Using Glob to find where a function is called. Glob matches file names, not contents.",
  "Reading the whole codebase before searching. It fills context with noise.",
 ],
 "tip": "Inside files: Grep. File names: Glob. One unique spot: Edit. Whole file: Write.",
 "references": G,
 "sections": [{"title": "What current Claude Code does",
   "body": "The docs say Edit needs its old_string to match exactly and appear exactly once, unless replace_all is set. Write creates or overwrites a whole file.\n\nOne change the guide doesn't mention: on macOS, Linux and WSL, Claude Code now leaves the Glob and Grep tools out of the default set and searches with find and grep through Bash instead. Naming Glob or Grep in --tools or --allowedTools (or the SDK equivalent) brings them back. The idea the exam tests is the same: search names versus search contents."}],
 "examples": [{"title": "Tracing a wrapper",
   "scenario": "A utils module re-exports functions under new names. To find every use, first list what the module exports, then search for each exported name across the codebase.",
   "takeaway": "Find the names first, then search for each one."}],
 "terms": [{"term": "Grep", "definition": "Content search tool built on ripgrep."}, {"term": "Glob", "definition": "File-name pattern matching tool."}],
 "check": [{"q": "Edit fails because the text appears in three places. What now?", "a": "Give a longer, unique snippet, use replace_all if every copy should change, or Read the file and Write the full new version."}],
 "sources": [S["tools_ref"]],
}
