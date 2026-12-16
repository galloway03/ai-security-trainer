"""CCAR-F Domain 1 lessons: Agentic Architecture & Orchestration (27%).

Scope follows the guide's task statements 1.1-1.7, reworded. Technical facts are checked
against the Anthropic docs listed in SRC (opened December 2026). Where the guide and current
docs differ, the lesson says so.
"""
from runner import code

SRC = {
 "loop": {"title": "Claude Agent SDK docs: How the agent loop works", "url": "https://code.claude.com/docs/en/agent-sdk/agent-loop.md"},
 "tooluse": {"title": "Claude API docs: How to implement tool use", "url": "https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use"},
 "subagents": {"title": "Claude Agent SDK docs: Subagents in the SDK", "url": "https://code.claude.com/docs/en/agent-sdk/subagents"},
 "hooks": {"title": "Claude Agent SDK docs: Intercept and control agent behavior with hooks", "url": "https://code.claude.com/docs/en/agent-sdk/hooks"},
 "sessions": {"title": "Claude Agent SDK docs: Work with sessions", "url": "https://code.claude.com/docs/en/agent-sdk/sessions"},
 "cli_sessions": {"title": "Claude Code docs: Sessions (name, resume, branch)", "url": "https://code.claude.com/docs/en/sessions.md"},
 "memory": {"title": "Claude Code docs: How Claude remembers your project", "url": "https://code.claude.com/docs/en/memory.md"},
 "bea": {"title": "Anthropic Engineering: Building effective agents", "url": "https://www.anthropic.com/research/building-effective-agents"},
 "research": {"title": "Anthropic Engineering: How we built our multi-agent research system", "url": "https://www.anthropic.com/engineering/multi-agent-research-system"},
}
GUIDE = ["ccarf-guide-v1.2"]

L = {}

L["1.1"] = {
 "summary": "An agent is a loop: call Claude, run the tools it asks for, send back the results, repeat. stop_reason tells you whether to keep going.",
 "points": [
  "When stop_reason is \"tool_use\", run each requested tool and send the results back in the next message. When it is \"end_turn\", Claude is done.",
  "Tool results go back into the conversation, so Claude can reason about what it just learned before choosing the next step.",
  "In an agent, Claude picks the next tool from what it has seen so far. In a fixed workflow, your code decides the order ahead of time.",
  "A turn limit (max_turns) or spend limit (max_budget_usd) is a safety net for runaway loops, not the normal way to finish.",
 ],
 "traps": [
  "Ending the loop because the reply sounds finished (\"done\", \"all set\") or because it contains text. Claude can write text and ask for a tool in the same reply.",
  "Using an iteration cap as the main stop signal. It cuts off work that was going fine.",
 ],
 "tip": "If an option ends the loop by reading words in the reply, it's almost always wrong. Look for the one that checks stop_reason.",
 "references": GUIDE,
 "sections": [
  {"title": "One pass through the loop",
   "body": "Your code sends the conversation and the tool definitions. Claude answers with text, tool requests, or both. If it asked for tools, your code runs them and adds a tool_result for each one, matched by tool_use_id. Then it calls Claude again.\n\nIn the Agent SDK this loop is built in. It keeps going until Claude replies with no tool calls, then returns a result message with the final text, cost and session ID.",
   "bullets": ["\"tool_use\": run the tools, add results, call again.", "\"end_turn\": show the final answer.", "Other values such as \"max_tokens\" or \"refusal\" need their own handling, not another blind loop."]},
 ],
 "examples": [
  {"title": "The reply that sounded finished",
   "scenario": "A support agent's loop stops whenever the reply contains the word \"done\". A customer asks for a refund. Claude writes \"Done checking the order, now I'll process the refund\" and asks for process_refund in the same reply. The loop stops, and the refund never happens.",
   "takeaway": "End the loop on stop_reason, not on wording."},
 ],
 "code": [code("c11_stop_reason.py", "Wording versus stop_reason",
               "Three scripted turns. Stopping on the word \"done\" quits early; stopping on stop_reason finishes the job.")],
 "terms": [
  {"term": "stop_reason", "definition": "The field in Claude's reply that says why it stopped: for example tool_use (wants a tool run) or end_turn (finished)."},
  {"term": "tool_result", "definition": "The message block your code sends back with a tool's output, linked to the request by tool_use_id."},
 ],
 "check": [
  {"q": "Claude's reply has a text block and a tool_use block, and stop_reason is \"tool_use\". What should the loop do?", "a": "Run the tool, add the result, and call Claude again. The text doesn't mean it's finished."},
  {"q": "Is max_turns a good way to end a normal run?", "a": "No. It's a safety limit. A normal run ends when Claude stops asking for tools."},
 ],
 "sources": [SRC["loop"], SRC["tooluse"]],
}

L["1.2"] = {
 "summary": "In a hub-and-spoke design, one coordinator plans the work, hands pieces to subagents, and combines what comes back. All traffic goes through the coordinator.",
 "points": [
  "The coordinator splits the task, decides which subagents to use, collects results, and handles their errors.",
  "Subagents start with their own fresh context. They don't see the coordinator's conversation unless it's put in their prompt.",
  "Pick subagents to fit the question. A simple question shouldn't run every stage of the pipeline.",
  "Give each subagent a distinct slice (a subtopic or source type) to avoid duplicated work, and check the combined result for gaps.",
 ],
 "traps": [
  "Splitting a broad topic too narrowly, so whole areas never get researched.",
  "Letting subagents talk to each other directly. You lose one place to watch, log and handle errors.",
 ],
 "tip": "When a report misses whole areas, suspect how the coordinator split the task before blaming the subagents.",
 "references": GUIDE,
 "sections": [
  {"title": "Why the coordinator sits in the middle",
   "body": "Routing everything through one coordinator gives you a single place to see what happened, retry or skip failed work, and decide what each subagent gets to see. After the first round, the coordinator can review the draft, notice what's missing, and send targeted follow-up tasks before writing the final answer.\n\nAnthropic's write-up of its own research system describes a lead agent that plans and starts subagents to search different aspects in parallel. It also notes the cost: in their data, multi-agent systems used about 15 times the tokens of a chat."},
 ],
 "examples": [
  {"title": "A report with a hole in it",
   "scenario": "Asked about AI in the creative industries, the coordinator only creates subtasks for digital art and graphic design. Every subagent does good work, but music, writing and film never appear in the report.",
   "takeaway": "Broad questions need broad decomposition. Check coverage before synthesis."},
 ],
 "terms": [
  {"term": "Coordinator (orchestrator)", "definition": "The agent that plans, delegates to subagents, and combines their results."},
  {"term": "Hub and spoke", "definition": "A design where all messages between subagents pass through one central coordinator."},
 ],
 "check": [
  {"q": "Subagents return excellent results but the report misses major subtopics. Where is the likely fault?", "a": "In the coordinator's task split. It never asked anyone to cover those subtopics."},
 ],
 "sources": [SRC["subagents"], SRC["research"]],
}

L["1.3"] = {
 "summary": "Subagents are started with a tool call, and the prompt you pass is all they know. Put the findings, file paths and goals they need right in it.",
 "points": [
  "Claude starts a subagent with the Agent tool. The guide calls it \"Task\": it was renamed in Claude Code v2.1.63, and some SDK messages still say \"Task\".",
  "To let a coordinator start subagents without prompts, include the tool in allowedTools.",
  "Each AgentDefinition has a description (when to use it), a prompt (its system prompt), and optionally tools and a model.",
  "Start several subagents in one reply to run them at the same time. Pass data with structure, such as claim, source and date, so attribution survives.",
 ],
 "traps": [
  "Assuming a subagent can see the coordinator's earlier messages or a previous subagent's results.",
  "Giving subagents step-by-step scripts instead of a goal and what \"good\" looks like.",
 ],
 "tip": "If a subagent \"forgot\" something, ask whether it was ever in the subagent's prompt.",
 "references": GUIDE,
 "sections": [
  {"title": "What a subagent receives",
   "body": "A normal subagent gets its own system prompt, the prompt string from the Agent tool call, the project CLAUDE.md (when settings are loaded), and its tool definitions. It doesn't get the parent's conversation, tool results or system prompt. A fork is the exception: it copies the conversation so far.\n\nIn current versions a subagent runs in the background by default and its report arrives later. Claude waits when it needs the report for its next step, and you can ask it to wait in the prompt.",
   "bullets": ["Only channel from parent to child: the prompt string.", "Only thing back: the subagent's final message.", "Name differences: tool_use blocks say \"Agent\"; the system:init tool list still says \"Task\"."]},
 ],
 "examples": [
  {"title": "The synthesis agent with nothing to synthesize",
   "scenario": "A coordinator tells its synthesis subagent \"combine the findings above\". The subagent can't see anything above, so it writes a generic summary with no sources.",
   "takeaway": "Paste the findings, with their sources, into the subagent's prompt."},
 ],
 "terms": [
  {"term": "Agent tool", "definition": "The tool Claude uses to start a subagent. Called \"Task\" before Claude Code v2.1.63, and in the exam guide."},
  {"term": "AgentDefinition", "definition": "The SDK settings for one subagent type: description, prompt, and optional tools, model and more."},
 ],
 "check": [
  {"q": "How do you make three research subagents run at once?", "a": "Have the coordinator request all three in a single reply, not one per turn."},
  {"q": "The guide says allowedTools must include \"Task\". What do current docs say?", "a": "Use \"Agent\". The tool was renamed in Claude Code v2.1.63; some SDK messages still show \"Task\"."},
 ],
 "sources": [SRC["subagents"]],
}

L["1.4"] = {
 "summary": "If a step must always happen first, enforce it in code. Prompts make it likely; code makes it certain. When you hand off to a person, send a summary they can act on.",
 "points": [
  "A prompt such as \"always verify identity first\" works most of the time, but not every time. For money, identity or compliance, block the next tool in code until the earlier step has succeeded.",
  "Example: refuse process_refund until get_customer has returned a verified customer ID.",
  "Split a message with several problems into separate items, look into each, then answer once.",
  "A human who takes over can't see the transcript. Give them the customer ID, what went wrong, amounts, and what you recommend.",
 ],
 "traps": [
  "Fixing a skipped verification step by making the prompt more forceful. It lowers the failure rate; it doesn't remove it.",
  "Escalating with \"see the conversation above\". The person on the other end doesn't have it.",
 ],
 "tip": "Words like \"always\", \"must\" or \"financial\" in a question point to an answer that enforces the rule in code.",
 "references": GUIDE,
 "sections": [
  {"title": "Prompt guidance versus enforcement",
   "body": "Claude Code's own docs make the same point about CLAUDE.md: it is treated as context, not enforced configuration, and to block an action regardless of what Claude decides you use a hook. The same logic applies in your own agents: put must-happen rules in code that runs before the tool, and keep prompts for guidance and judgment."},
 ],
 "examples": [
  {"title": "Refunds to the wrong account",
   "scenario": "Logs show the agent sometimes calls process_refund straight after the customer gives a name, skipping get_customer. A few refunds went to the wrong account with the same name.",
   "takeaway": "Add a gate that blocks process_refund until a verified customer ID exists."},
 ],
 "terms": [
  {"term": "Prerequisite gate", "definition": "Code that blocks a tool until an earlier step has succeeded."},
  {"term": "Handoff summary", "definition": "A short, structured note for the human taking over: who, what happened, amounts, and the recommended next step."},
 ],
 "check": [
  {"q": "Verification is skipped in 8% of conversations. Strongest fix?", "a": "A programmatic gate that blocks the refund tool until verification succeeds."},
 ],
 "sources": [SRC["memory"], SRC["hooks"]],
}

L["1.5"] = {
 "summary": "Hooks are your code running at fixed points in the loop. PreToolUse can block a call; PostToolUse can clean up a result before Claude sees it.",
 "points": [
  "A PreToolUse hook can deny a call (permissionDecision \"deny\" with a reason). The tool never runs and Claude gets the reason instead.",
  "A PostToolUse hook can add context (additionalContext) or replace the tool's output (updatedToolOutput) before Claude reads it.",
  "Use a matcher such as \"Write|Edit\" or a tool name so the hook runs only for the tools you care about.",
  "Hooks give guaranteed behavior; prompt instructions give likely behavior. Pick hooks when a rule must hold every time.",
 ],
 "traps": [
  "Asking the model to \"convert all dates to ISO 8601\" when tools return mixed formats. Normalize them in a hook instead.",
  "Thinking a hook on Write and Edit also catches a file written by a Bash command. It doesn't unless Bash is matched too.",
 ],
 "tip": "Block or redirect before the call: PreToolUse. Clean up or reshape after the call: PostToolUse.",
 "references": GUIDE,
 "sections": [
  {"title": "Two kinds of interception",
   "body": "Before a call, a hook sees the tool name and input. It can allow, deny, or ask for approval. That's where business rules go, such as stopping refunds over a set amount and sending them to a person.\n\nAfter a call, a hook sees the result. That's where you make data consistent: different tools may return Unix timestamps, ISO dates or numeric status codes. Converting them in one place means Claude always reasons over the same format.",
   "bullets": ["Hooks run in your app, outside Claude's context, so they don't use context space.", "updatedToolOutput works for built-in and MCP tools; the older updatedMCPToolOutput only for MCP tools."]},
 ],
 "examples": [
  {"title": "Three date formats",
   "scenario": "Orders come back with Unix timestamps, billing with ISO 8601 strings, and shipping with a numeric status code. The agent sometimes compares them wrongly and tells customers a refund is late when it isn't.",
   "takeaway": "Normalize all three in a PostToolUse hook."},
 ],
 "code": [code("c15_normalize.py", "Making tool results look the same",
               "The kind of change a PostToolUse hook makes: one date format and readable status names, whichever tool answered.")],
 "terms": [
  {"term": "PreToolUse", "definition": "Hook event before a tool runs. Can allow, deny or ask."},
  {"term": "PostToolUse", "definition": "Hook event after a tool returns. Can add context or replace the output."},
 ],
 "check": [
  {"q": "Refunds over $500 must always go to a human. Where does that rule belong?", "a": "In a PreToolUse hook (or equivalent code) that blocks the call and starts the escalation."},
 ],
 "sources": [SRC["hooks"], SRC["loop"]],
}

L["1.6"] = {
 "summary": "Use a fixed chain of steps when the work is predictable. Let the agent plan as it goes when you can't know the steps up front.",
 "points": [
  "Prompt chaining runs fixed steps in order, each using the last one's output. It trades some speed for accuracy by making each step easier.",
  "Dynamic decomposition makes new subtasks based on what it finds. It suits open-ended work such as investigating a bug or a legacy codebase.",
  "For a large code review, check each file on its own, then do a separate pass for problems that cross files. One giant pass spreads attention too thin.",
  "For an open-ended task, map the structure first, find the high-impact areas, then make a plan you update as you learn.",
 ],
 "traps": [
  "Using a rigid pipeline for an investigation whose next step depends on what you just found.",
  "Reviewing 14 files in one pass and getting uneven, contradictory feedback.",
 ],
 "tip": "Known steps: chain. Unknown steps: decompose as you go.",
 "references": GUIDE,
 "sections": [
  {"title": "Two patterns from Anthropic's guidance",
   "body": "Anthropic's \"Building effective agents\" describes prompt chaining as splitting a task into a sequence where each call works on the previous output, best when the task splits cleanly into fixed subtasks. It describes orchestrator-workers as a central model breaking down the task as it goes, best when you can't predict the subtasks, such as how many files a coding change will touch."},
 ],
 "examples": [
  {"title": "Tests for a legacy codebase",
   "scenario": "Asked to \"add thorough tests\" to an old codebase, an agent starts writing tests for the first file it sees. A better plan: map the modules, find the riskiest and most-used code, test that first, and adjust when hidden dependencies turn up.",
   "takeaway": "Open-ended work needs a plan that changes with what you find."},
 ],
 "terms": [
  {"term": "Prompt chaining", "definition": "A fixed sequence of model calls, each working on the previous output."},
  {"term": "Dynamic decomposition", "definition": "Creating subtasks during the work, based on what has been found so far."},
 ],
 "check": [
  {"q": "A PR changes 14 files and the single-pass review is inconsistent. Better design?", "a": "Review each file separately, then run a separate pass for issues that cross files."},
 ],
 "sources": [SRC["bea"], SRC["research"]],
}

L["1.7"] = {
 "summary": "Resume a session when its earlier context is still true. Fork it to try another approach. Start fresh with a summary when old tool results are out of date.",
 "points": [
  "In Claude Code, name a session (claude -n name, or /rename) and come back with claude --resume name.",
  "In the Agent SDK, resume takes a session ID; continue picks the most recent session; fork_session (forkSession in TypeScript) makes a new branch and leaves the original unchanged.",
  "Sessions save the conversation, not your files. A forked agent's file edits are real for every session in that folder.",
  "If files changed since the last session, tell the resumed session exactly what changed, or start a new one with a short summary.",
 ],
 "traps": [
  "Resuming a session whose file reads are now wrong and trusting its old conclusions.",
  "Thinking a fork protects your files. It only branches the conversation.",
 ],
 "tip": "Mostly still true: resume. Want to compare two approaches: fork. Mostly out of date: start fresh with a summary.",
 "references": GUIDE,
 "sections": [
  {"title": "Resume, fork or start over",
   "body": "Resuming brings back everything from before: files read, analysis done, decisions made. That's ideal when little has changed. It's risky when the code has moved on, because Claude may reason from stale tool results.\n\nForking copies the history into a new session with its own ID, so you can try, say, two refactoring approaches from the same analysis. Starting fresh with a structured summary costs a little setup but avoids stale context.",
   "bullets": ["Claude Code CLI: claude --continue (latest), claude --resume (picker), claude --resume name.", "Agent SDK: continue, resume=session_id, fork_session=True.", "SDK sessions are stored under ~/.claude/projects/."]},
 ],
 "examples": [
  {"title": "Yesterday's analysis, today's code",
   "scenario": "You analyzed a module yesterday, then a teammate refactored two of its files overnight. Resuming as-is, Claude cites functions that no longer exist.",
   "takeaway": "Tell it which files changed so it re-reads them, or start fresh with a summary."},
 ],
 "terms": [
  {"term": "Resume", "definition": "Continue a specific earlier session with its full history."},
  {"term": "Fork", "definition": "Start a new session from a copy of an existing one's history. The original stays as it was."},
 ],
 "check": [
  {"q": "You want to compare two testing strategies from the same codebase analysis. Which session feature fits?", "a": "Fork the session once for each strategy."},
 ],
 "sources": [SRC["sessions"], SRC["cli_sessions"]],
}
