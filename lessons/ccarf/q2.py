"""CCAR-F Domain 2 questions (54): Tool Design & MCP Integration."""
from qhelp import Bank, fix
B = Bank("D2"); q = B.q

# ---- 2.1 tool descriptions (11)
q("2.1", "s1", "get_customer is described as \"Retrieves customer information\" and lookup_order as \"Retrieves order details\". Claude often calls get_customer when users ask about orders. What's the best first fix?",
  "Rewrite both descriptions with inputs, example questions, and when to use the other tool",
  [("Add a routing classifier that picks the tool before Claude sees the request", "A classifier adds complexity before fixing the cheap, direct cause: thin descriptions."),
   ("Merge both into one get_data tool that returns customer and order data together", "Merging hides the distinction and returns unneeded data."),
   ("Add ten few-shot examples of order questions to the system prompt", "Examples can help later, but the descriptions are the root cause.")],
  "Descriptions are Claude's main way to choose between tools.", ["tooluse"], 1)
q("2.1", "s3", "analyze_content and analyze_document have nearly identical descriptions and get mixed up. Which change best removes the overlap?",
  "Rename analyze_content to extract_web_results and describe it as web-only",
  [("Give both tools the same longer description so Claude reads them carefully", "Identical descriptions keep them indistinguishable."),
   ("Remove the descriptions and rely on the names alone", "Less information makes selection worse."),
   ("Tell Claude in the system prompt to alternate between the two tools", "Alternating ignores which tool actually fits the input.")],
  "Clear names plus specific descriptions separate overlapping tools.", ["tooluse"], 1)
q("2.1", "s3", "A generic analyze_document tool is used for summaries, fact checks and data extraction, with uneven results. What's the recommended redesign?",
  "Split it into tools with defined jobs, such as extract_data_points, summarize_content and verify_claim_against_source",
  [("Keep one tool and add a mode parameter with free-text values", "A free-text mode keeps the ambiguity inside one tool."),
   ("Keep one tool but lengthen its description to list every possible use", "A longer catch-all description still leaves Claude guessing how to call it."),
   ("Replace it with a general-purpose fetch_url tool", "That's even broader.")],
  "Purpose-specific tools with clear input and output contracts are easier to use correctly.", ["tooluse"], 2)
q("2.1", "s1", "Your tool descriptions are excellent, yet Claude keeps calling check_policy first for every message. The system prompt says \"Always check the policy before you respond.\" What's happening?",
  "Keyword-heavy wording in the system prompt is overriding the tool descriptions",
  [("check_policy's description is too long and attracts attention", "Long, clear descriptions aren't the cause here."),
   ("Claude always picks the first tool in the list", "Tool order isn't how Claude selects tools."),
   ("The model needs tool_choice set to \"auto\" to choose freely", "auto is the default when tools are provided.")],
  "Review system prompts for wording that creates unintended tool associations.", ["tooluse"], 2)
q("2.1", "s1", "Which item is least important in a tool description?",
  "The name of the engineer who wrote the tool",
  [("What input format the tool expects, with an example", "Input format helps Claude call it correctly."),
   ("When to use a similar tool instead", "Boundaries prevent misrouting."),
   ("Edge cases, such as what happens with no matches", "Edge cases help Claude interpret results.")],
  "Descriptions should help Claude choose and call the tool.", ["tooluse"], 1)
q("2.1", "s4", "A search_code tool's description says only \"Searches code.\" Claude prefers Bash grep instead. What should the description add?",
  "What it can do that grep can't, the query syntax, and what results look like",
  [("A warning that grep is forbidden in this repository", "That's a policy matter; it doesn't explain the tool's value."),
   ("The tool's version number and the date it was last updated", "Version details don't help selection."),
   ("A short note asking Claude to prefer it over every other tool", "Pleading without explaining capability is weak.")],
  "Detailed capability descriptions stop Claude defaulting to familiar built-ins.", ["tooluse", "cc_mcp"], 2)
q("2.1", "s1", "Two refund tools exist: refund_card and refund_store_credit. Which description pattern best prevents misuse?",
  "Each says when it applies and names the other tool for the other case",
  [("Both say \"Processes refunds\" to keep them short", "Identical, short descriptions cause misrouting."),
   ("Only refund_card is described; the other is left blank", "A blank description leaves Claude guessing."),
   ("Both list every field in the refunds database table", "Database detail doesn't help choose between them.")],
  "Cross-referencing boundaries helps Claude route between similar tools.", ["tooluse"], 1)
q("2.1", "s3", "A tool that verifies claims returns {\"supported\": true|false|\"unclear\"}. Why put this in the description?",
  "So Claude knows how to interpret each result, including the unclear case",
  [("Because the API rejects tools whose outputs aren't described", "No such API rule."),
   ("So the output is validated against the description automatically", "Descriptions aren't validators."),
   ("Because describing outputs shortens the model's responses", "That's not the purpose.")],
  "Describing outputs and edge cases helps Claude use results correctly.", ["tooluse"], 2)
q("2.1", "s1", "After you sharpen two tool descriptions, misrouting drops but doesn't vanish on vague requests like \"check my stuff\". What's a reasonable next step?",
  "Add a few examples of ambiguous requests and which tool fits each, with the reason",
  [("Go back to the shorter descriptions, which caused less confusion", "The shorter ones caused more misrouting."),
   ("Remove one of the two tools", "Loses needed capability."),
   ("Raise the temperature so Claude explores both tools", "Randomness doesn't improve selection.")],
  "Few-shot examples help with ambiguous cases once descriptions are clear.", ["examples"], 2)
q("2.1", "s4", "Why is a description often more effective than a clever tool name?",
  "Claude reads the description to learn purpose, inputs and limits that a name can't carry",
  [("Names are ignored by the model when it selects tools", "Names matter too; they just carry less information."),
   ("Descriptions are executed as code before the tool runs", "Descriptions are text, not code."),
   ("Longer descriptions always increase accuracy, however written", "Quality matters, not length alone.")],
  "Descriptions are the main selection signal.", ["tooluse"], 1)
q("2.1", "s1", "Which system prompt line is most likely to create an unintended tool association?",
  "\"Whenever a customer mentions an account, call get_customer.\"",
  [("\"Be concise and friendly.\"", "Tone guidance doesn't point at a tool."),
   ("\"Explain refund policy clearly when asked about it.\"", "That doesn't name a tool."),
   ("\"Ask a clarifying question if a request is unclear.\"", "General behavior, not tied to a tool.")],
  "Keyword triggers in prompts can override better tool choices (for instance when \"account\" appears in an order question).", ["tooluse"], 2)

# ---- 2.2 structured errors (11)
q("2.2", "s1", "A tool returns \"Operation failed\" for timeouts, invalid inputs and policy refusals alike. What's the main problem?",
  "Claude can't tell whether to retry, fix the input, or explain a policy",
  [("The message is too short for Claude to read reliably", "Length isn't the issue; missing structure is."),
   ("Errors should be thrown as exceptions, not returned", "Returning errors in the result is how the model sees them."),
   ("The same message wastes tokens on every failure", "Token cost isn't the main problem.")],
  "Uniform errors prevent appropriate recovery.", ["mcp_tools"], 1)
q("2.2", "s1", "In MCP, how should a tool report that its own operation failed so the model can respond?",
  "Return a result with isError: true and an explanation",
  [("Return a JSON-RPC protocol error", "Protocol errors are for things like unknown tools; the spec says tool failures belong in the result."),
   ("Return an empty success result", "The model would think it worked."),
   ("Close the connection so the client retries automatically", "That isn't how tool failures are reported.")],
  "The MCP spec reports tool execution errors in the result with isError.", ["mcp_tools"], 2)
q("2.2", "s1", "A refund is refused because the order is outside the 30-day window. Which error metadata fits?",
  "errorCategory \"business\", isRetryable false, and a customer-friendly reason",
  [("errorCategory \"transient\", isRetryable true", "Retrying won't change the policy."),
   ("errorCategory \"permission\", isRetryable true", "It isn't an access problem, and retrying won't help."),
   ("No metadata; just the text \"Refund failed\"", "That hides why, so the agent can't explain it.")],
  "Policy violations aren't retryable and need a clear explanation.", [], 1)
q("2.2", "s3", "A search tool finds no articles matching a query. What should it return?",
  "A successful result showing zero matches",
  [("An error with errorCategory \"transient\"", "Nothing failed; the search worked."),
   ("An error with isRetryable true so the agent tries again", "Retrying the same query will find nothing again."),
   ("A permission error", "Access wasn't the problem.")],
  "Valid empty results aren't errors.", ["mcp_tools"], 1)
q("2.2", "s3", "A subagent's database call times out once, then succeeds on retry. What should reach the coordinator?",
  "Just the successful result; the subagent handled the transient error itself",
  [("A full error report about the first timeout", "Recovered transient errors don't need to clutter the coordinator."),
   ("A request asking the coordinator whether to retry", "The subagent can retry transient failures locally."),
   ("Nothing at all, since the first attempt failed", "The result succeeded and should be returned.")],
  "Recover locally; propagate only what you can't resolve.", [], 2)
q("2.2", "s3", "A subagent can't reach its source after three retries. What should it send the coordinator?",
  "The failure type, what it tried, any partial results, and possible alternatives",
  [("An empty list marked as success", "That hides the failure."),
   ("Only the text \"search unavailable\"", "Too little for the coordinator to decide."),
   ("A request to stop the whole research run", "One failure shouldn't end the workflow.")],
  "Structured context lets the coordinator choose a recovery path.", [], 2)
q("2.2", "s1", "Which error is most clearly retryable?",
  "The payments service returned 503 Service Unavailable",
  [("The customer ID format is invalid", "The input must change first; retrying the same call fails again."),
   ("The user lacks permission to view this account", "Access won't change on retry."),
   ("The refund exceeds the allowed amount", "Policy won't change on retry.")],
  "Transient service errors are the retryable kind.", [], 1)
q("2.2", "s1", "Why include a customer-friendly description in a business-rule error?",
  "So the agent can explain the outcome to the customer accurately",
  [("So the agent can retry with different wording", "Rewording won't change a policy."),
   ("Because MCP requires a field named description", "No such required field."),
   ("So the error can be logged in a format the client parses", "Logging isn't the main purpose.")],
  "Clear reasons let the agent communicate appropriately.", [], 1)
q("2.2", "s1", "A tool's input is a date in the past for a future booking. What kind of error is this?",
  "A validation error, which Claude can fix by changing the input",
  [("A transient error, which Claude should retry unchanged", "Retrying unchanged repeats the same bad input."),
   ("A permission error requiring escalation", "Nothing about access."),
   ("A protocol error the model never sees", "The spec treats invalid input data as a tool execution error the model should see.")],
  "Validation errors tell the model what to correct.", ["mcp_tools"], 2)
q("2.2", "s1", "Why does an isRetryable flag save effort?",
  "It stops the agent from wasting attempts on errors that can't succeed",
  [("It makes every retry faster", "Speed isn't affected."),
   ("It lets the server retry on the agent's behalf", "The flag informs; it doesn't trigger retries."),
   ("It hides failures from the user", "It's about deciding next steps, not hiding.")],
  "Retry metadata prevents pointless repeats.", [], 1)
q("2.2", "s3", "Which distinction matters most when a search returns nothing?",
  "Whether the search ran and found nothing, or failed to run",
  [("Whether the results were sorted by date", "Sorting doesn't apply to empty results."),
   ("Whether the query used quotes", "Syntax detail, not the key distinction."),
   ("Whether the coordinator asked politely", "Irrelevant.")],
  "Access failures need retry decisions; valid empty results don't.", ["mcp_tools"], 1)

# ---- 2.3 tool distribution and tool_choice (11)
q("2.3", "s3", "Each research subagent has all 18 tools. Tool choices are often poor. What's the best fix?",
  "Give each subagent only the 4 or 5 tools its role needs",
  [("Add a description of all 18 tools to every subagent's system prompt", "More text about too many tools keeps the decision hard."),
   ("Switch every subagent to a larger model to handle the choice", "The decision complexity remains."),
   ("Set tool_choice to \"any\" for every subagent", "That forces a tool call but doesn't improve which one.")],
  "Fewer, role-specific tools improve selection.", ["subagents"], 1)
q("2.3", "s3", "The synthesis subagent keeps running web searches. What's the best change?",
  "Remove search from it and give it a narrow verify_fact tool for quick checks",
  [("Tell it in the prompt never to search", "Prompt-only limits are weaker than removing the tool."),
   ("Give it more search tools so its searches are better", "It shouldn't be searching at all."),
   ("Merge synthesis and search into one agent", "That loses specialization.")],
  "Scope tools to roles, with small cross-role tools for frequent needs.", ["subagents"], 2)
q("2.3", "s3", "Why replace a general fetch_url tool with load_document?",
  "load_document can check that URLs are valid document links before fetching",
  [("load_document is faster because it skips the network", "It still fetches; the gain is constraint."),
   ("fetch_url is deprecated in MCP", "Not a spec matter."),
   ("load_document returns more data than fetch_url", "More data isn't the goal.")],
  "Constrained tools reduce misuse.", [], 2)
q("2.3", "s6", "Per the exam guide, which tool_choice setting ensures Claude calls some tool rather than replying with text?",
  "\"any\"",
  [("\"auto\"", "auto lets Claude reply with text instead."),
   ("\"none\"", "none prevents tool use."),
   ("\"tool\" with no name", "The tool option needs a name.")],
  "\"any\" requires a tool call. Current docs note some newer models reject it.", ["tooluse"], 1)
q("2.3", "s6", "Per the guide, how do you make Claude call extract_metadata before anything else?",
  "Set tool_choice to {\"type\": \"tool\", \"name\": \"extract_metadata\"} for that request",
  [("List extract_metadata first in the tools array", "Order doesn't force selection."),
   ("Set tool_choice to \"auto\" and describe it as important", "auto leaves the choice to Claude."),
   ("Set tool_choice to \"none\" and ask for metadata in text", "That blocks tool use.")],
  "Forced selection names the tool. Some current models return an error for this.", ["tooluse"], 2)
q("2.3", "s6", "You call Claude Opus 5.5 with tool_choice \"any\" and get a 400 error. According to current API docs, what should you use instead?",
  "\"auto\" with strict tool use, or structured outputs for a fixed JSON reply",
  [("\"any\" with a longer system prompt", "The model rejects \"any\" regardless of prompt."),
   ("\"tool\" naming the extraction tool", "Named forcing is rejected too on those models."),
   ("Manual extended thinking with \"any\"", "Manual extended thinking also rejects \"any\".")],
  "The docs list Opus 5.5 among models that return 400 for \"any\" or \"tool\", and recommend auto with strict tools.", ["tooluse", "strict"], 3)
q("2.3", "s6", "Which tool_choice is the default when you provide tools?",
  "\"auto\"",
  [("\"any\"", "Not the default."),
   ("\"none\"", "That's the default when no tools are provided."),
   ("\"tool\"", "Requires a name and isn't default.")],
  "The docs: auto is the default with tools.", ["tooluse"], 1)
q("2.3", "s3", "A coordinator needs to answer quick fact checks in synthesis, but complex research gaps should still be handled carefully. What's the design?",
  "Give synthesis a narrow verification tool, and route bigger gaps back to the coordinator",
  [("Give synthesis the full search toolset for flexibility", "Leads to role creep and misuse."),
   ("Ban all verification during synthesis", "Frequent small checks would then require round trips."),
   ("Have synthesis ask the user to check facts", "Pushes work onto the user.")],
  "Scoped cross-role tools for frequent needs; complex cases via the coordinator.", ["subagents"], 2)
q("2.3", "s6", "Which risk comes with forcing a specific tool on every turn of a multi-step extraction?",
  "Claude can never move on to other tools or finish with a reply",
  [("The tool's schema stops being enforced", "Forcing doesn't disable schemas."),
   ("The API bills the request twice", "No such billing rule."),
   ("Claude ignores the tool's description", "Descriptions still apply.")],
  "Force the first step, then process later steps in follow-up turns without forcing.", ["tooluse"], 3)
q("2.3", "s3", "What happens to agents given tools outside their specialization?",
  "They tend to misuse them, duplicating other agents' work",
  [("They ignore those tools completely", "The guide notes they tend to use them."),
   ("They become faster overall", "Extra choices slow decisions."),
   ("They lose access to their own tools", "Tools aren't lost that way.")],
  "Out-of-role tools invite misuse.", [], 1)
q("2.3", "s6", "What does tool_choice \"none\" do?",
  "Prevents Claude from using any tools for that request",
  [("Lets Claude pick any tool", "That's \"any\"."),
   ("Removes the tools from the conversation history", "It doesn't edit history."),
   ("Forces Claude to call the first tool", "No.")],
  "none blocks tool use.", ["tooluse"], 1)

# ---- 2.4 MCP integration (11)
q("2.4", "s4", "Your team wants everyone to use the same GitHub MCP server without sharing tokens. What's the setup?",
  "Commit .mcp.json with ${GITHUB_TOKEN}, and have each developer set the variable",
  [("Commit .mcp.json with a shared team token pasted in", "Secrets in the repo are a leak."),
   ("Have each developer add the server at user scope by hand", "Works, but isn't shared config; the team setup drifts."),
   ("Put the token in CLAUDE.md so Claude can read it", "Never put secrets in instruction files.")],
  ".mcp.json supports ${VAR} expansion for credentials.", ["cc_mcp"], 1)
q("2.4", "s4", "You want to try an experimental MCP server without affecting teammates. Where should it go?",
  "User scope, stored in ~/.claude.json",
  [("The project's .mcp.json", "That's shared with the team."),
   ("The project CLAUDE.md", "CLAUDE.md doesn't configure MCP servers."),
   ("A .claude/rules/ file", "Rules carry instructions, not server config.")],
  "User scope is personal and applies across your projects.", ["cc_mcp"], 1)
q("2.4", "s4", "The same server name is defined in local, project and user scope. Which definition does Claude Code use?",
  "Local",
  [("Project", "Local outranks project."),
   ("User", "User is lowest of the three."),
   ("It merges fields from all three", "The docs say entries aren't merged across scopes.")],
  "Precedence: local, then project, then user.", ["cc_mcp"], 2)
q("2.4", "s4", "What happens the first time Claude Code sees a project-scoped server in .mcp.json in an interactive session?",
  "It asks for your approval before using it",
  [("It runs it silently", "The docs describe an approval prompt."),
   ("It refuses it until an admin signs it", "No signing step."),
   ("It converts it to user scope", "Scope doesn't change.")],
  "Project servers need approval for security.", ["cc_mcp"], 2)
q("2.4", "s4", "Your team needs Jira access in Claude Code. A maintained community MCP server exists. What's the guide's advice?",
  "Use the existing server, and build custom servers only for team-specific workflows",
  [("Build your own Jira server so you control it", "Duplicates effort for a standard integration."),
   ("Use Bash with curl to call the Jira API", "Loses structured tools."),
   ("Copy Jira data into CLAUDE.md", "Stale and bloated.")],
  "Prefer existing servers for standard integrations.", [], 1)
q("2.4", "s4", "An agent makes many exploratory calls to discover which database tables exist. What MCP feature would reduce this?",
  "Expose the schema as an MCP resource the agent can read",
  [("Add a sleep between calls", "Doesn't reduce calls."),
   ("Raise the tool timeout", "Doesn't reduce calls."),
   ("Merge all tables into one table", "Not practical or relevant.")],
  "Resources let agents see what's available without exploration.", ["cc_mcp", "tools_ref"], 2)
q("2.4", "s4", "Two MCP servers are connected. Which statement is true?",
  "Tools from both servers are available to the agent at the same time",
  [("Only the first server's tools load", "All configured servers' tools are discovered."),
   ("You must switch between servers per request", "No switching needed."),
   ("Tools load only after the agent asks for each one by name", "Tools are discovered at connection."),],
  "The guide: tools from all configured servers are available simultaneously.", ["cc_mcp"], 2)
q("2.4", "s4", "Claude keeps using Bash grep instead of your MCP code-search tool, which understands symbol references. What's the fix?",
  "Expand the MCP tool's description to explain its abilities and outputs",
  [("Uninstall Bash", "Breaks many other tasks."),
   ("Rename the MCP tool to grep", "Confusing and may collide with expectations."),
   ("Lower the MCP tool's timeout", "Unrelated.")],
  "Detailed descriptions stop Claude defaulting to familiar built-ins.", ["cc_mcp"], 1)
q("2.4", "s4", "Which syntax gives a default when an environment variable is unset in .mcp.json?",
  "${API_URL:-https://api.example.com}",
  [("$API_URL || https://api.example.com", "Not the documented syntax."),
   ("{{API_URL | default}}", "Template syntax not supported."),
   ("%API_URL%", "Windows-style variables aren't used.")],
  "The docs list ${VAR} and ${VAR:-default}.", ["cc_mcp"], 2)
q("2.4", "s4", "Where is a project-scoped MCP server stored?",
  ".mcp.json at the project root",
  [("~/.claude.json", "That holds local and user scope."),
   (".claude/mcp/servers.json", "There's no such file; the scope table names .mcp.json at the project root."),
   ("CLAUDE.md", "Instructions only.")],
  "Project scope uses .mcp.json, shared via version control.", ["cc_mcp"], 1)
q("2.4", "s4", "A teammate says the shared MCP server works for them but not for you. Your .mcp.json matches theirs. What's a likely cause?",
  "You haven't set the environment variable the config references",
  [("MCP servers only work for the person who added them", "Project scope is shared."),
   (".mcp.json is ignored on all machines but the creator's", "It's read by everyone's Claude Code."),
   ("You need to copy their ~/.claude.json", "That's personal config, not the fix.")],
  "${VAR} expansion reads each person's environment.", ["cc_mcp"], 2)

# ---- 2.5 built-in tools (10)
q("2.5", "s4", "You need every place a function named calculateTax is called. Which tool fits?",
  "Grep, to search file contents",
  [("Glob, to match file names", "Glob finds files by name, not text inside them."),
   ("Read on every file in the repo", "Wasteful compared with a search."),
   ("Write, to create an index file", "Doesn't search anything.")],
  "Content search is Grep's job.", ["tools_ref"], 1)
q("2.5", "s4", "You need all test files matching **/*.test.tsx. Which tool fits?",
  "Glob",
  [("Grep", "Grep searches contents."),
   ("Edit", "Edit changes files."),
   ("Bash with a rm command", "Destructive and unrelated.")],
  "Glob matches file path patterns.", ["tools_ref"], 1)
q("2.5", "s4", "Edit fails because the text you want to change appears in four places. What are the documented options?",
  "Supply more surrounding text to make it unique, or set replace_all to change every copy",
  [("Run Edit four times with the same text", "It fails each time while the match isn't unique."),
   ("Use Glob to pick the right occurrence", "Glob matches file names."),
   ("Delete the file and start over", "Destructive and unnecessary.")],
  "Edit needs a unique match unless replace_all is set; Read plus Write is a fallback.", ["tools_ref"], 2)
q("2.5", "s4", "What's the most efficient way to understand an unfamiliar codebase's refund flow?",
  "Grep for refund entry points, then Read the files they lead to",
  [("Read every file in the repository first", "Fills context with irrelevant code."),
   ("Glob for all files, then Write a summary", "No content was examined."),
   ("Ask the user to explain the code", "The agent can investigate itself.")],
  "Build understanding incrementally: search, then read selectively.", ["tools_ref"], 1)
q("2.5", "s4", "A helper module re-exports functions under different names. How do you find all real uses?",
  "List the module's exported names, then search for each name across the codebase",
  [("Search only for the original function names", "Misses uses through the new names."),
   ("Read the helper module and stop", "Doesn't find callers."),
   ("Glob for files named helper*", "Finds files, not usages.")],
  "Identify exported names, then search for each.", [], 2)
q("2.5", "s4", "When is Write preferable to Edit?",
  "When replacing a file's whole content or creating a new file",
  [("When changing one line that appears once", "Edit is safer for a targeted change."),
   ("When searching for a pattern", "Write doesn't search."),
   ("When the file is read-only", "Write doesn't bypass protections.")],
  "Write creates or overwrites whole files.", ["tools_ref"], 1)
q("2.5", "s4", "On a current Linux install of Claude Code, you notice Claude searching with find and grep through Bash rather than Glob and Grep. Why?",
  "Claude Code leaves Glob and Grep out of the default tool set on macOS, Linux and WSL",
  [("Glob and Grep were removed from Claude Code entirely", "They still exist and can be enabled."),
   ("Your project has a deny rule for Glob and Grep", "The default set excludes them without any rule."),
   ("Bash is always faster, so Claude ignores the tools", "The reason is the default tool set.")],
  "Naming Glob or Grep in --tools or --allowedTools brings them back.", ["tools_ref"], 3)
q("2.5", "s4", "Edit's old_string differs from the file by one space of indentation. What happens?",
  "The edit fails, because the match must be exact",
  [("Claude Code fixes the indentation automatically", "Exact matching is required."),
   ("The nearest match is replaced", "Edit doesn't do fuzzy matching."),
   ("The whole file is replaced", "That's Write, not Edit.")],
  "A single whitespace difference is enough to miss.", ["tools_ref"], 2)
q("2.5", "s4", "Which tool searches with ripgrep regex syntax?",
  "Grep",
  [("Glob", "Glob uses glob patterns on paths."),
   ("Read", "Read loads a file."),
   ("Edit", "Edit replaces text.")],
  "Grep is built on ripgrep.", ["tools_ref"], 1)
q("2.5", "s4", "An agent reads 200 files before answering a question about one module. What's the better habit?",
  "Search first to find the few relevant files, then read only those",
  [("Read the files faster in parallel", "Still floods context."),
   ("Read only the first 100 files", "Arbitrary and may miss the right ones."),
   ("Write the files into one big file first", "Pointless and slow.")],
  "Targeted search keeps context focused.", [], 1)

# ---- length balancing
F = lambda i, o, n: fix(B, i, o, n)
F("c2.1-001", "Merge both into one get_data tool that returns customer and order data together", "Merge both into one get_data tool that always returns the customer record and every order together")
F("c2.1-004", "check_policy's description is too long and attracts attention", "check_policy's description is so long and detailed that it draws Claude's attention first")
F("c2.1-006", "A short note asking Claude to prefer it over every other tool", "A short note asking Claude to always prefer it over grep and every other search tool")
F("c2.1-007", "Only refund_card is described; the other is left blank", "Only refund_card gets a description; refund_store_credit is left blank to save tokens")
F("c2.1-008", "So the output is validated against the description automatically", "So the API validates every tool output against the description automatically")
F("c2.1-009", "Go back to the shorter descriptions, which caused less confusion", "Go back to the original shorter descriptions, since shorter text causes less confusion")
F("c2.1-011", "\"Ask a clarifying question if a request is unclear.\"", "\"Ask a short clarifying question whenever a request is unclear.\"")
F("c2.2-001", "The message is too short for Claude to read reliably", "The message is too short for Claude to read and interpret reliably")
F("c2.2-007", "The user lacks permission to view this account", "The calling user lacks permission to view this customer's account")
F("c2.2-008", "So the error can be logged in a format the client parses", "So the error can be logged in a format that the MCP client parses")
F("c2.2-009", "A transient error, which Claude should retry unchanged", "A transient error, which Claude should simply retry unchanged")
F("c2.2-010", "It lets the server retry on the agent's behalf", "It tells the MCP server to retry the call automatically on the agent's behalf")
F("c2.3-002", "Give it more search tools so its searches are better", "Give it more search tools so its own searches are at least higher quality")
F("c2.3-003", "load_document is faster because it skips the network", "load_document is faster, because it reads from a local cache instead of the network")
F("c2.3-005", "Set tool_choice to \"none\" and ask for metadata in text", "Set tool_choice to \"none\" and ask for the metadata as plain text in the reply")
F("c2.3-009", "The tool's schema stops being enforced", "The tool's input schema stops being enforced on later turns")
F("c2.3-011", "Removes the tools from the conversation history", "Removes the tools and earlier tool calls from the conversation history")
F("c2.4-001", "Have each developer add the server at user scope by hand", "Have each developer add the server at user scope by hand, using their own token")
F("c2.4-004", "It refuses it until an admin signs it", "It refuses to start it until an admin signs the file")
F("c2.4-007", "Tools load only after the agent asks for each one by name", "Tools from the second server load only after the agent asks for each one by name")
F("c2.4-009", "$API_URL || https://api.example.com", "$API_URL || \"https://api.example.com\"")
F("c2.4-011", ".mcp.json is ignored on all machines but the creator's", ".mcp.json is ignored on every machine except the creator's")
F("c2.5-006", "When changing one line that appears once", "When changing one line that appears once in the file")
F("c2.5-008", "Claude Code fixes the indentation automatically", "Claude Code fixes the indentation automatically and applies it")
F("c2.5-007", "Glob and Grep were removed from Claude Code entirely", "Glob and Grep were removed from Claude Code entirely in a recent release")
F("c2.5-004", "Glob for all files, then Write a summary", "Glob for every file in the repo, then Write a summary of the file list")
F("c2.3-010", "They lose access to their own tools", "They lose reliable access to their own core tools")
F("c2.2-011", "Whether the results were sorted by date", "Whether the empty results were sorted by date or by relevance")
F("c2.2-001", "Claude can't tell whether to retry, fix the input, or explain a policy", "Claude can't tell whether to retry, fix input, or explain")
F("c2.2-009", "A validation error, which Claude can fix by changing the input", "A validation error that Claude fixes by changing the input")
F("c2.3-002", "Remove search from it and give it a narrow verify_fact tool for quick checks", "Remove search and give it a narrow verify_fact tool instead")
F("c2.3-005", "Set tool_choice to {\"type\": \"tool\", \"name\": \"extract_metadata\"} for that request", "Set tool_choice to {\"type\": \"tool\", \"name\": \"extract_metadata\"}")
F("c2.3-009", "Claude can never move on to other tools or finish with a reply", "Claude can't move on to other tools or finish the task")
F("c2.3-010", "They tend to misuse them, duplicating other agents' work", "They tend to misuse them and duplicate others' work")
F("c2.4-001", "Commit .mcp.json with ${GITHUB_TOKEN}, and have each developer set the variable", "Commit .mcp.json using ${GITHUB_TOKEN}; each developer sets it")
F("c2.4-011", "You haven't set the environment variable the config references", "You haven't set the environment variable it references")
F("c2.5-006", "When replacing a file's whole content or creating a new file", "When replacing a whole file or creating a new one")
F("c2.5-007", "Glob and Grep were removed from Claude Code entirely in a recent release", "Glob and Grep were removed from Claude Code entirely in a recent release, so Bash is the only way to search")
F("c2.3-007", "\"tool\"", "\"tool\" (forced)")
F("c2.5-009", "Edit", "Edit (exact match)")
F("c2.4-002", "The project's .mcp.json", "The project's .mcp.json, marked \"experimental\"")
F("c2.1-010", "Longer descriptions always increase accuracy, however written", "Longer descriptions always increase selection accuracy, however they're written")
from qhelp import fixwhy
W = lambda i, o, n: fixwhy(B, i, o, n)
W("c2.2-011", "Irrelevant.", "How results are ordered doesn't matter when there are none.")
W("c2.3-011", "That's \"any\".", "Letting Claude pick any tool describes \"any\" or \"auto\", not \"none\".")
W("c2.3-011", "No.", "No setting forces the first tool in the list.")
W("c2.4-008", "Unrelated.", "Timeouts don't change which tool Claude prefers.")
