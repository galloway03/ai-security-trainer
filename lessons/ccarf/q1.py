"""CCAR-F Domain 1 questions (81): Agentic Architecture & Orchestration."""
from qhelp import Bank
B = Bank("D1"); q = B.q

# ---- 1.1 agentic loops (12)
q("1.1", "s1", "Your support agent's loop sends a request, runs any tools Claude asks for, and appends the results. Which condition should end the loop and show the reply to the customer?",
  "stop_reason is \"end_turn\"",
  [("The reply contains a text block", "Claude can return text and a tool request in the same reply, so text alone doesn't mean it's finished."),
   ("The reply mentions the word \"resolved\"", "Parsing wording is unreliable; the reply can sound finished while still requesting a tool."),
   ("Ten iterations have passed", "A fixed cap is a safety net, not the normal way to finish. It cuts off work that was going fine.")],
  "end_turn means Claude has finished. tool_use means run the tools and call again.", ["tooluse", "loop"], 1)
q("1.1", "s1", "Claude's reply has stop_reason \"tool_use\" and two tool_use blocks. What must the next request contain?",
  "A tool_result for each tool_use block, matched by tool_use_id",
  [("Only the result of the first tool, then the second on the next turn", "Each requested tool needs its result before Claude continues; splitting them across turns breaks the expected pairing."),
   ("A new user message asking Claude to summarize the tools' output", "Claude needs the actual tool results, not a request to summarize something it hasn't received."),
   ("The tool outputs pasted into the system prompt", "Tool results go back as tool_result blocks in the conversation, not in the system prompt.")],
  "Every tool_use block gets a matching tool_result in the next user message.", ["tooluse"], 2)
q("1.1", "s1", "A developer's loop stops as soon as Claude's reply includes any text. Customers report that refunds are promised but never issued. What's the most likely cause?",
  "Claude wrote text and requested process_refund in the same reply, and the loop stopped before running the tool",
  [("The refund tool's description is too short for Claude to select it", "Claude did request the tool; the loop never ran it. That's a control-flow bug, not a selection problem."),
   ("The model hit its output token limit mid-reply", "That would show as stop_reason \"max_tokens\", and doesn't explain a consistent pattern of promised but unissued refunds."),
   ("Tool results are appended to the conversation history", "Appending results is correct and required. It doesn't cause tools to be skipped.")],
  "Text plus tool_use in one reply is normal. Only stop_reason tells you whether to continue.", ["loop"], 2)
q("1.1", "s4", "Which description best fits an agent rather than a fixed workflow?",
  "Claude decides which tool to call next based on what earlier tool results showed",
  [("Code calls three prompts in a fixed order, each using the last one's output", "That's prompt chaining, a predefined workflow, not model-driven decisions."),
   ("A classifier routes each request to one of four fixed prompts", "Routing is a workflow pattern; the paths are decided in advance by code."),
   ("A script runs the same tool sequence for every request", "A pre-set sequence is the opposite of letting the model decide.")],
  "Anthropic describes agents as systems where the model directs its own process and tool use.", ["bea"], 1)
q("1.1", "s4", "Why does the loop add each tool result to the conversation before calling Claude again?",
  "So Claude can reason about the new information when deciding its next step",
  [("So the API can cache the tool output for future sessions", "Caching isn't the purpose; Claude simply needs the result in context to use it."),
   ("Because the API rejects requests that contain no new user text", "The point is giving Claude the data, not satisfying a text requirement."),
   ("So the tool can be retried automatically if it failed", "Retries are your code's job; appending results is about Claude seeing them.")],
  "Tool results become context for the next decision.", ["tooluse", "loop"], 1)
q("1.1", "s1", "Your loop sometimes runs forever on unusual requests. Which change keeps correct behavior while protecting against runaways?",
  "Keep stopping on stop_reason, and add a turn or budget cap as a safety limit",
  [("Replace the stop_reason check with a cap of 5 iterations", "A cap as the main stop cuts off legitimate multi-step work."),
   ("Stop whenever Claude's text says it is done", "Wording isn't a reliable signal, and runaway loops can still say anything."),
   ("Remove tools after the first turn so Claude must answer", "That breaks tasks that need several tool calls.")],
  "stop_reason is the normal stop; max_turns or max_budget_usd guard against runaways.", ["loop"], 2)
q("1.1", "s1", "Claude's reply ends with stop_reason \"max_tokens\". What should the loop do?",
  "Treat it as incomplete output and handle it, for example by allowing more tokens or continuing",
  [("Treat it like end_turn and show the reply as final", "max_tokens means the output was cut off; showing it as complete can give truncated answers."),
   ("Treat it like tool_use and run the tools in the reply", "max_tokens isn't a tool request; a cut-off reply may hold a partial tool call."),
   ("Discard the reply and restart the conversation", "Restarting throws away valid context; handle the truncation instead.")],
  "Only tool_use means run tools, and only end_turn means done. Other stop reasons need their own handling.", ["loop"], 3)
q("1.1", "s4", "Which loop design is an anti-pattern according to agent-loop best practice?",
  "Ending the loop when the assistant's message contains no question marks",
  [("Running every tool Claude requests, then calling Claude again", "That is the normal loop."),
   ("Passing each tool_result back with its tool_use_id", "That is required for Claude to match results to requests."),
   ("Ending the loop when stop_reason is end_turn", "That is the correct way to end.")],
  "Parsing natural-language signals to decide termination is unreliable.", ["loop"], 1)
q("1.1", "s1", "In the Claude Agent SDK, when does the built-in loop end on its own?",
  "When Claude produces a response with no tool calls",
  [("After the first tool result is returned", "The SDK keeps looping while Claude asks for tools."),
   ("When the response contains more than one text block", "Text blocks don't end the loop; the absence of tool calls does."),
   ("When the SDK's default turn limit of 10 is reached", "The docs list no default turn limit; max_turns is unlimited unless you set it.")],
  "The SDK repeats until a response has no tool calls, then returns a result message.", ["loop"], 2)
q("1.1", "s4", "A developer wants Claude to decide among Read, Grep and a custom MCP tool for each step of an investigation. What's the key design choice?",
  "Provide the tools and let the loop run until Claude stops requesting them",
  [("Hard-code the order Grep, then Read, then the MCP tool", "A fixed order removes the model's ability to adapt to what it finds."),
   ("Send one request with all tool outputs precomputed", "Precomputing every tool defeats the point of letting Claude choose."),
   ("Ask Claude to list all steps first, then run them without feedback", "Without feeding results back, Claude can't adjust its plan.")],
  "Model-driven tool selection needs a loop that feeds results back.", ["loop", "bea"], 2)
q("1.1", "s1", "Your loop sets max_turns=3 on an agent that needs 3 tool-using turns plus a final answer. What happens?",
  "The run stops with error_max_turns before the final answer",
  [("Claude finishes normally because the final answer doesn't count as a turn", "The docs say to count the final text-only response as a turn too."),
   ("The SDK automatically extends the limit by one", "There's no automatic extension; the result reports the limit was hit."),
   ("Claude skips the last tool call to fit the limit", "Claude doesn't plan around the cap; the loop simply stops.")],
  "Count each tool-using turn plus one for the final reply when setting max_turns.", ["loop"], 3)
q("1.1", "s1", "What should your code do with a tool_use block whose tool name it doesn't recognize?",
  "Return a tool_result marked as an error explaining the tool doesn't exist",
  [("Skip it silently and call Claude again", "A missing result leaves Claude without feedback and breaks the pairing of requests and results."),
   ("End the loop and show Claude's text to the user", "Ending early abandons the task instead of letting Claude recover."),
   ("Run the closest-named tool instead", "Guessing could run the wrong action, such as a refund instead of a lookup.")],
  "Every tool_use needs a result; an error result lets Claude correct itself.", ["tooluse"], 2)

# ---- 1.2 coordinator-subagent (12)
q("1.2", "s3", "A research coordinator produces reports that never cover music or film when asked about \"AI in the creative industries\". Each subagent's work is good. What's the root cause?",
  "The coordinator split the topic too narrowly when assigning subtasks",
  [("The web search subagent's tool description is too vague", "Subagents did good work on what they were given; they were never asked about music or film."),
   ("The synthesis subagent dropped findings during summarization", "Synthesis can't drop findings that were never gathered."),
   ("Subagents need the coordinator's full conversation history", "History wouldn't add missing subtasks; the decomposition was incomplete.")],
  "Coverage gaps that every subagent shares point to the coordinator's decomposition.", ["research"], 2)
q("1.2", "s3", "Why route all subagent communication through the coordinator rather than letting subagents message each other?",
  "It gives one place to observe, handle errors, and control what information flows where",
  [("Subagents can't technically call tools that other subagents own", "The reason is design and control, not a technical limit."),
   ("It makes each subagent's context window larger", "Routing doesn't change context window size."),
   ("It lets subagents share one conversation history", "Subagents keep isolated contexts either way.")],
  "Hub-and-spoke gives observability, consistent error handling and controlled flow.", ["research"], 1)
q("1.2", "s3", "A user asks the research system \"what year was the company founded?\". The coordinator still runs search, analysis, synthesis and report agents. What should change?",
  "The coordinator should judge the query's complexity and call only the subagents it needs",
  [("Add a fifth agent to check whether the others were necessary", "More agents add cost; the coordinator should decide up front."),
   ("Run the subagents in parallel to make the full pipeline faster", "Parallelism doesn't fix running unnecessary stages."),
   ("Give the report agent a shorter prompt", "The issue is invoking unneeded agents, not prompt length.")],
  "Coordinators should select subagents dynamically, not always run the full pipeline.", ["research"], 1)
q("1.2", "s3", "Two search subagents keep returning the same sources. What's the best fix?",
  "Assign each subagent a distinct subtopic or source type",
  [("Have the synthesis agent remove duplicates at the end", "That treats the symptom and still wastes the duplicated searches."),
   ("Give both subagents the same, more detailed prompt", "Identical prompts tend to produce identical searches."),
   ("Lower the number of results each search returns", "Fewer results doesn't stop the overlap.")],
  "Partition the scope so subagents don't duplicate each other.", ["research"], 1)
q("1.2", "s3", "After synthesis, the coordinator notices the report has thin coverage of regulation. What does an iterative refinement loop do next?",
  "Send targeted queries about regulation to the search and analysis subagents, then re-run synthesis",
  [("Publish the report with a note that regulation is out of scope", "Declaring scope away isn't refinement; the gap can be filled."),
   ("Ask the synthesis agent to expand the regulation section from its own knowledge", "That invents content without sources."),
   ("Re-run the entire pipeline from the original query", "Re-running everything wastes work; targeted follow-up is better.")],
  "Evaluate for gaps, re-delegate with targeted queries, and synthesize again until coverage is enough.", ["research"], 2)
q("1.2", "s3", "Which statement about subagent context is true?",
  "Subagents start without the coordinator's conversation history unless it's put in their prompt",
  [("Subagents automatically inherit the coordinator's tool results", "The docs say subagents don't receive the parent's tool results."),
   ("Subagents share memory with each other between invocations", "Each subagent's context is isolated."),
   ("Subagents see the coordinator's system prompt", "The parent's system prompt isn't passed to a normal subagent.")],
  "A non-fork subagent starts fresh; only the Agent tool's prompt carries context from the parent.", ["subagents"], 1)
q("1.2", "s3", "Anthropic's write-up of its multi-agent research system reports a trade-off. What is it?",
  "Better results on broad research at a much higher token cost",
  [("Lower cost but less accurate answers", "The write-up reports higher token use, not lower cost."),
   ("Faster answers but no ability to cite sources", "Its system includes a citation step."),
   ("Better results only on single, narrow factual questions", "It says multi-agent systems excel at breadth-first queries.")],
  "The post reports multi-agent systems used about 15 times the tokens of chats, worth it for high-value tasks.", ["research"], 2)
q("1.2", "s3", "Which job belongs to the coordinator rather than a subagent?",
  "Deciding how to split the question and combining the results",
  [("Running a specific web search with a given query", "That's a subagent task."),
   ("Extracting key facts from one document", "Document analysis is delegated to a subagent."),
   ("Checking a single claim against its source", "That's a focused subtask."),],
  "The coordinator decomposes, delegates, aggregates and handles errors.", ["research"], 1)
q("1.2", "s3", "A subagent fails. In a hub-and-spoke design, who decides whether to retry, skip, or try a different source?",
  "The coordinator",
  [("The next subagent in the sequence", "Subagents don't direct each other in hub-and-spoke."),
   ("The synthesis subagent", "Synthesis combines results; it doesn't manage failures."),
   ("The end user, through an error message", "The system should attempt recovery before involving the user.")],
  "Central error handling is one of the main reasons for routing through the coordinator.", ["research"], 1)
q("1.2", "s3", "Why are multi-agent designs especially suited to open-ended research?",
  "The steps can't be predicted ahead of time, and independent directions can be explored in parallel",
  [("They guarantee the same answer every run", "Nothing in the design guarantees identical output."),
   ("They use fewer tokens than a single agent", "Anthropic reports they use many more tokens."),
   ("They remove the need for tool descriptions", "Subagents still rely on well-described tools.")],
  "Anthropic's post notes research is hard to plan in advance and benefits from parallel exploration.", ["research"], 2)
q("1.2", "s3", "A coordinator splits \"impact of remote work\" into productivity, real estate, and mental health. The final report misses city tax revenue, a key part of the user's question. Where should the fix go?",
  "Into the coordinator's decomposition, so it checks the plan covers every part of the question",
  [("Into the search subagent's prompt, telling it to search more broadly", "The search agent was correctly doing its assigned topic."),
   ("Into synthesis, telling it to add tax revenue from its own knowledge", "That adds unsourced content."),
   ("Into the report agent, adding a tax revenue heading", "A heading without research is empty.")],
  "Missing coverage is fixed where tasks are assigned.", ["research"], 2)
q("1.2", "s1", "A support coordinator uses three subagents: billing, shipping and account. A customer asks only about a delayed parcel. What's the best behavior?",
  "Call only the shipping subagent",
  [("Call all three so nothing is missed", "Calling unneeded agents adds cost and latency without benefit."),
   ("Call billing first, then shipping", "Billing isn't relevant to this request."),
   ("Answer from the coordinator without tools", "The coordinator needs shipping data to answer accurately.")],
  "Choose subagents based on what the request actually needs.", ["research"], 1)

# ---- 1.3 subagent invocation and context (12)
q("1.3", "s3", "Your coordinator can't start any subagents; its calls are refused for lack of permission. The guide says allowedTools must include \"Task\". With current Claude Code, what should you add?",
  "\"Agent\", the current name of the subagent tool",
  [("\"Subagent\"", "There's no tool by that name."),
   ("\"Read\" and \"Grep\"", "Those are file tools; they don't let the coordinator start subagents."),
   ("\"WebSearch\"", "Search permission doesn't cover spawning subagents.")],
  "The tool was renamed from Task to Agent in Claude Code v2.1.63; the docs say to allow \"Agent\". Some messages still show \"Task\".", ["subagents"], 2)
q("1.3", "s3", "The synthesis subagent's report has no citations, though the search subagent returned URLs. The coordinator told synthesis to \"combine the findings above\". What's wrong?",
  "Synthesis never received the findings; they must be included in its prompt",
  [("Synthesis needs WebSearch to re-find the URLs", "Re-searching duplicates work; it just needs the existing findings."),
   ("The search subagent should have written citations into a shared memory", "Subagents don't share memory between invocations."),
   ("The model can't produce citations without a CitationAgent", "The real problem is missing input, not a missing agent type.")],
  "The Agent tool's prompt string is the only context passed from parent to subagent.", ["subagents"], 2)
q("1.3", "s3", "How do you make three search subagents run at the same time?",
  "Have the coordinator request all three subagents in a single response",
  [("Start one per turn and tell each to hurry", "One per turn is sequential."),
   ("Give one subagent three times the tools", "That's one agent, not three in parallel."),
   ("Set max_turns to 3 on the coordinator", "max_turns limits turns; it doesn't create parallelism.")],
  "Several Agent tool calls in one response run concurrently.", ["subagents"], 1)
q("1.3", "s3", "When passing findings from search to synthesis, why use structured data (claim, source, page, date) rather than prose?",
  "It keeps content separate from metadata so attribution survives",
  [("Prose takes more tokens than JSON in every case", "Token count isn't the main reason, and isn't always true."),
   ("Subagents can't read prose prompts", "Subagents read prose fine; structure is about preserving attribution."),
   ("The Agent tool only accepts JSON prompts", "The prompt is a string; structure is a design choice.")],
  "Structured content-plus-metadata keeps sources attached through synthesis.", ["subagents"], 2)
q("1.3", "s3", "A coordinator prompt lists twelve exact steps for each subagent. Results are rigid and miss useful leads. What's a better approach?",
  "State the research goal and quality criteria, and let the subagent choose its steps",
  [("Add more steps to cover the missed leads", "More script makes the agents even less adaptable."),
   ("Remove the subagents and do all research in the coordinator", "That loses parallelism and context isolation."),
   ("Run each step as a separate subagent", "Over-fragmenting adds overhead without improving judgment.")],
  "Goals and criteria let subagents adapt; procedures make them rigid.", ["research"], 2)
q("1.3", "s3", "Which AgentDefinition field tells Claude when to use a subagent?",
  "description",
  [("prompt", "prompt is the subagent's own system prompt, not the routing hint."),
   ("tools", "tools limits what the subagent can do."),
   ("model", "model selects which model runs it.")],
  "The docs describe description as natural language about when to use the agent.", ["subagents"], 1)
q("1.3", "s3", "You want a document-analysis subagent that can read files but never edit them. What should its definition include?",
  "A tools list limited to read-only tools such as Read, Grep and Glob",
  [("An instruction in its prompt saying \"don't edit files\"", "A prompt instruction is guidance, not a restriction."),
   ("model: \"haiku\"", "Model choice doesn't limit tools."),
   ("A description that mentions read-only analysis", "The description affects when it's used, not what it can do.")],
  "The tools field restricts what the subagent can call.", ["subagents"], 1)
q("1.3", "s3", "In current Claude Code, what happens by default when a coordinator spawns a subagent?",
  "It runs in the background and its report arrives later; Claude waits when it needs the report",
  [("The coordinator is paused until the user approves the subagent", "There's no default user approval step for subagents."),
   ("The subagent shares the coordinator's context window", "Subagents have their own context."),
   ("The subagent's full transcript is copied into the coordinator", "Only the final message returns to the parent.")],
  "Current docs: subagents run in the background by default (status async_launched).", ["subagents"], 3)
q("1.3", "s3", "What does a coordinator receive back from a subagent?",
  "The subagent's final message",
  [("Every tool call and result the subagent made", "Intermediate calls stay inside the subagent."),
   ("A copy of the subagent's system prompt", "The coordinator doesn't need or get that."),
   ("Nothing; results go straight to the user", "Results return to the parent.")],
  "Context isolation: only the final message returns, which keeps the coordinator's context lean.", ["subagents"], 1)
q("1.3", "s4", "You analyzed a codebase and want to compare two refactoring approaches from that same starting point. Which mechanism fits?",
  "Fork the session so each branch starts with the shared analysis",
  [("Start two fresh subagents with no context", "They'd have to redo the analysis."),
   ("Resume the same session twice in a row", "Resuming continues one line of history; it doesn't branch."),
   ("Write both approaches in one long prompt", "That mixes the approaches instead of exploring each cleanly.")],
  "Forking copies the history into a new session; the original stays unchanged.", ["sessions"], 2)
q("1.3", "s3", "Your subagents each lose track of which documents earlier agents already analyzed. What's the most reliable fix?",
  "Include the list of analyzed documents in each subagent's prompt",
  [("Tell subagents to remember across invocations", "Subagents don't keep memory between invocations."),
   ("Give subagents access to the coordinator's history through a tool", "The history isn't exposed that way; pass what they need."),
   ("Increase each subagent's model size", "A bigger model can't know what it wasn't told.")],
  "Explicit context in the prompt is how subagents learn what came before.", ["subagents"], 2)
q("1.3", "s3", "Which detection logic stays correct across SDK versions when checking whether Claude spawned a subagent?",
  "Match tool_use blocks named either \"Agent\" or \"Task\"",
  [("Match only \"Task\"", "Current versions emit \"Agent\" in tool_use blocks."),
   ("Match only \"Agent\"", "Versions before v2.1.63 emitted \"Task\"."),
   ("Look for the word \"subagent\" in Claude's text", "Text is not a reliable signal.")],
  "The docs recommend matching both names.", ["subagents"], 3)

# ---- 1.4 enforcement and handoff (12)
q("1.4", "s1", "Logs show the agent sometimes calls process_refund before get_customer has verified the customer. What's the most reliable fix?",
  "Block process_refund in code until get_customer has returned a verified customer ID",
  [("Add \"ALWAYS verify first\" in capitals to the system prompt", "Stronger wording lowers the failure rate but can't guarantee order."),
   ("Add few-shot examples of verifying first", "Examples help but remain probabilistic."),
   ("Put get_customer first in the tools list", "Tool order doesn't enforce call order.")],
  "When order must always hold, enforce it in code.", ["hooks", "memory"], 1)
q("1.4", "s1", "When are prompt instructions alone acceptable for workflow order?",
  "When an occasional mistake is low-risk and easy to correct",
  [("When the step involves moving money", "Financial steps need deterministic enforcement."),
   ("When identity must be verified first", "Identity checks need enforcement."),
   ("When a regulator requires the order", "Compliance requirements need guarantees.")],
  "Prompts have a non-zero failure rate; save them for steps where that's tolerable.", ["memory"], 2)
q("1.4", "s1", "An agent escalates a dispute to a human, whose screen shows only the ticket, not the chat. What should the handoff include?",
  "Customer ID, the root cause found, amounts involved, and a recommended action",
  [("A link to the full transcript", "The guide's scenario assumes the human can't see the transcript."),
   ("\"Customer is upset, please help\"", "Too little to act on."),
   ("The agent's full reasoning log", "Too long and unstructured for a quick handoff.")],
  "A structured summary lets the human act without the transcript.", [], 1)
q("1.4", "s1", "A customer writes: \"My order arrived damaged, I was charged twice, and I want to change my address.\" What's the best handling?",
  "Split it into three issues, look into each, then reply with one combined resolution",
  [("Handle the first issue and ask the customer to write again for the others", "That forces extra contacts for issues the agent could handle."),
   ("Escalate because there are several issues", "Several issues isn't a reason to escalate."),
   ("Answer all three from the first tool result", "Each issue needs its own investigation.")],
  "Decompose multi-concern requests, investigate each, and synthesize one answer.", [], 1)
q("1.4", "s1", "Which is an example of programmatic enforcement?",
  "A check that rejects refund calls when no verified customer ID is on record",
  [("A system prompt saying refunds need verification", "That's prompt guidance."),
   ("A few-shot example showing verification first", "Examples guide; they don't enforce."),
   ("A tool description saying \"call get_customer first\"", "Descriptions influence choices but don't block calls.")],
  "Enforcement is code that blocks the call.", ["hooks"], 1)
q("1.4", "s1", "Your team says the prompt already makes verification happen 99% of the time. Why might that still be unacceptable?",
  "One failure in a hundred can still send money to the wrong account; a code gate removes that risk",
  [("99% means the prompt is too long", "Length isn't the issue."),
   ("Claude ignores prompts entirely 1% of the time by design", "Not a documented behavior; the point is non-zero failure."),
   ("Verification only matters for new customers", "It matters for every financial operation.")],
  "Deterministic requirements need deterministic enforcement.", ["memory"], 2)
q("1.4", "s1", "Which detail is least useful in a handoff summary for a billing escalation?",
  "The agent's list of every tool it considered calling",
  [("The customer's account ID", "Needed to find the account."),
   ("The disputed amount and dates", "Needed to resolve the dispute."),
   ("The recommended next action", "Helps the human act quickly.")],
  "Handoffs should carry facts and recommendations, not internal deliberation.", [], 1)
q("1.4", "s1", "Where should a rule like \"never refund without verification\" live in a well-designed Agent SDK system?",
  "In code that runs before the refund tool, with the prompt explaining the rule too",
  [("Only in CLAUDE.md", "CLAUDE.md is context, not enforced configuration."),
   ("Only in the refund tool's description", "Descriptions guide selection but don't block calls."),
   ("Only in a post-run audit report", "An audit finds problems after the money moved.")],
  "Enforce in code; explaining it in the prompt helps Claude behave well too.", ["hooks", "memory"], 2)
q("1.4", "s1", "A customer's issue needs both an order lookup and a payment lookup that don't depend on each other. What's efficient?",
  "Request both lookups in the same turn",
  [("Do the order lookup, wait a turn, then the payment lookup", "Independent lookups don't need to be sequential."),
   ("Ask the customer which lookup to do first", "The agent can do both."),
   ("Do only the order lookup and guess the payment status", "Guessing risks a wrong answer.")],
  "Independent investigations can run in parallel before synthesis.", ["loop"], 2)
q("1.4", "s1", "Your prerequisite gate blocks process_refund. What should the blocked call return to Claude?",
  "A clear error saying verification is required first",
  [("An empty success result", "Claude would think the refund went through."),
   ("Nothing; just drop the call", "Claude needs feedback to recover."),
   ("A generic \"Operation failed\"", "Claude can't tell what to do next.")],
  "Clear feedback lets Claude run get_customer and try again.", ["hooks", "mcp_tools"], 1)
q("1.4", "s1", "Mid-conversation, the agent finds the customer's issue needs a manager's approval. What's the right move?",
  "Escalate with a structured summary of what's known and what's needed",
  [("Keep investigating until the customer gives up", "Stalling helps no one."),
   ("Approve it to keep the customer happy", "The agent lacks authority for that."),
   ("Tell the customer to contact a manager themselves", "The system should hand off, not push work to the customer.")],
  "Mid-process escalation needs a structured handoff.", [], 1)
q("1.4", "s1", "Which phrase in a requirement most strongly suggests programmatic enforcement?",
  "\"must happen before every refund, without exception\"",
  [("\"try to be friendly\"", "Tone guidance fits prompts."),
   ("\"prefer short answers\"", "A preference fits prompts."),
   ("\"usually check order history\"", "\"Usually\" allows exceptions.")],
  "Absolute, no-exception rules call for code enforcement.", [], 1)

# ---- 1.5 hooks (11)
q("1.5", "s1", "Refunds over $500 must always go to a human. Which mechanism guarantees this?",
  "A PreToolUse hook that denies large refund calls and starts escalation",
  [("A system prompt rule about the $500 limit", "Prompts are probabilistic."),
   ("A PostToolUse hook that reverses large refunds", "Reversing after the fact means the refund already ran."),
   ("A note in the refund tool's description", "Descriptions don't block calls.")],
  "PreToolUse runs before the tool and can deny the call.", ["hooks"], 1)
q("1.5", "s1", "Three MCP tools return dates as Unix seconds, ISO 8601 strings and day/month text. Claude sometimes compares them wrongly. What's the best fix?",
  "A PostToolUse hook that converts every date to one format before Claude sees it",
  [("A prompt telling Claude to convert all dates carefully", "Asking the model to convert is less reliable than doing it in code."),
   ("A PreToolUse hook that changes the tool inputs", "The problem is in the outputs."),
   ("Remove two of the tools", "That loses data you need.")],
  "PostToolUse hooks can replace tool output (updatedToolOutput) before Claude reads it.", ["hooks"], 2)
q("1.5", "s1", "How does a PreToolUse hook block a call in the Agent SDK?",
  "It returns a permission decision of \"deny\" with a reason",
  [("It throws away the tool's result after it runs", "That's after the call, not blocking it."),
   ("It edits the system prompt to forbid the tool", "Hooks don't rewrite the system prompt."),
   ("It sets max_turns to 0", "That ends the run rather than blocking one call.")],
  "A denied call doesn't run; Claude gets the reason instead.", ["hooks"], 2)
q("1.5", "s4", "A hook with matcher \"Write|Edit\" blocks writes to .env files. Claude writes .env using a Bash command. What happens?",
  "The hook doesn't run, because the call was Bash, not Write or Edit",
  [("The hook still blocks it because the file path matches", "Matchers test the tool name for tool hooks."),
   ("Claude Code refuses all Bash commands while the hook exists", "The hook has no effect on Bash."),
   ("The write fails because .env files are always protected", "There's no such built-in protection in this setup.")],
  "The docs note a Write|Edit matcher doesn't catch Bash writes.", ["hooks"], 3)
q("1.5", "s1", "Which statement about hooks versus prompt instructions is accurate?",
  "Hooks give deterministic guarantees; prompts give likely behavior",
  [("Hooks and prompts are equally reliable", "Only code can guarantee behavior."),
   ("Prompts are more reliable because Claude reads them every turn", "Reading isn't the same as guaranteed compliance."),
   ("Hooks work only for MCP tools", "Hooks work for built-in tools too.")],
  "Choose hooks when a rule must always hold.", ["hooks"], 1)
q("1.5", "s1", "A PostToolUse hook wants to add a note to a tool result without replacing it. Which field fits?",
  "additionalContext",
  [("updatedToolOutput", "That replaces the output rather than adding to it."),
   ("permissionDecision", "That's for allowing or denying a call before it runs."),
   ("systemMessage only", "additionalContext is the documented way to append to the tool result.")],
  "additionalContext appends; updatedToolOutput replaces.", ["hooks"], 3)
q("1.5", "s1", "Status codes come back as 0, 1, 2 from one tool and as words from another. Where should translation happen?",
  "In a hook after the tool returns, so Claude always sees the same words",
  [("In Claude's reasoning, guided by a lookup table in the prompt", "That's less reliable than code."),
   ("In the customer-facing reply template", "Claude would still reason over mixed codes."),
   ("In a nightly batch job", "Too late for live conversations.")],
  "Normalize data in code before the model processes it.", ["hooks"], 1)
q("1.5", "s1", "Do hooks consume space in Claude's context window?",
  "No; they run in your application, outside Claude's context",
  [("Yes; each hook's code is added to the system prompt", "Hook code isn't sent to the model."),
   ("Only PostToolUse hooks do", "Neither kind adds its code to context."),
   ("Only hooks with matchers do", "Matchers don't change this.")],
  "The agent loop docs say hooks run in your app, not inside the context window.", ["loop"], 2)
q("1.5", "s1", "A refund hook blocks a $900 refund. What makes the experience best for the customer?",
  "The hook redirects to an escalation step, and Claude explains a specialist will handle it",
  [("The hook ends the conversation", "Abrupt endings hurt the customer."),
   ("The hook silently lowers the refund to $500", "Changing amounts without consent is wrong."),
   ("Claude is told to retry until the hook allows it", "It will never be allowed."),],
  "Block and redirect to an alternative workflow.", ["hooks"], 2)
q("1.5", "s4", "You want to scope a hook so it runs only for one MCP server's tools. What does the matcher test?",
  "The tool name, such as mcp__<server>__<action>",
  [("The tool's description text", "Descriptions aren't matched."),
   ("The user's message", "Tool hooks match tool names."),
   ("The model's reply text", "Matchers don't look at replies.")],
  "MCP tools use the pattern mcp__<server>__<action>.", ["hooks"], 3)
q("1.5", "s1", "Which hook event is the right place to stop a dangerous shell command before it runs?",
  "PreToolUse",
  [("PostToolUse", "That fires after the command ran."),
   ("Stop", "That fires when the agent finishes."),
   ("PreCompact", "That fires before context compaction.")],
  "PreToolUse fires before a tool executes.", ["hooks", "loop"], 1)

# ---- 1.6 task decomposition (11)
q("1.6", "s4", "A PR touches 14 files. A single review pass gives shallow, contradictory feedback. What's the better design?",
  "Review each file on its own, then run a separate pass for cross-file issues",
  [("Use a bigger model for the single pass", "Attention dilution remains."),
   ("Review only the five largest files", "Skips files that may hold bugs."),
   ("Ask for fewer comments per file", "Fewer comments doesn't fix shallow analysis.")],
  "Per-file passes plus an integration pass avoid attention dilution.", ["bea"], 1)
q("1.6", "s4", "Which task suits a fixed prompt chain?",
  "Checking every PR for style, security and tests in the same order each time",
  [("Finding the root cause of an intermittent production bug", "Investigation steps depend on findings."),
   ("Adding tests to an unfamiliar legacy codebase", "Open-ended; needs adaptive planning."),
   ("Researching an unfamiliar market", "Open-ended; next steps depend on results.")],
  "Prompt chaining fits predictable tasks that split into fixed steps.", ["bea"], 1)
q("1.6", "s4", "\"Add comprehensive tests to this legacy codebase.\" What's the best first step?",
  "Map the structure and find high-impact areas before writing a prioritized plan",
  [("Write tests for files in alphabetical order", "Ignores risk and impact."),
   ("Write one test per function across the whole codebase", "Burns effort on low-value tests."),
   ("Ask Claude to write all tests in one pass", "Too large and unplanned.")],
  "Open-ended tasks need mapping first, then an adaptable plan.", ["bea"], 1)
q("1.6", "s4", "When is dynamic decomposition better than prompt chaining?",
  "When later steps depend on what earlier steps discover",
  [("When every input follows the same template", "That suits fixed chains."),
   ("When latency must be as low as possible", "Dynamic plans aren't faster by nature."),
   ("When you want identical output every time", "Fixed chains are more predictable.")],
  "Anthropic's guidance: orchestrator-workers fit when subtasks can't be predicted.", ["bea"], 1)
q("1.6", "s4", "Anthropic's \"Building effective agents\" describes prompt chaining's main trade-off as:",
  "Accepting more latency for higher accuracy by making each call easier",
  [("Lower cost by skipping the model for some steps", "That's not the stated trade-off."),
   ("More flexibility in exchange for less accuracy", "Chaining is less flexible, not more."),
   ("Parallel speed in exchange for consistency", "Chaining is sequential.")],
  "The post says chaining trades latency for accuracy.", ["bea"], 2)
q("1.6", "s4", "During a bug investigation, the agent finds the bug only occurs with one database driver. What should an adaptive plan do?",
  "Add new subtasks focused on that driver",
  [("Continue the original plan unchanged", "Ignores a key finding."),
   ("Restart the whole investigation", "Wastes what's been learned."),
   ("Report the bug as unreproducible", "It was just narrowed down.")],
  "Adaptive plans generate subtasks from what they discover.", ["bea"], 1)
q("1.6", "s4", "In a two-pass code review, what should the integration pass focus on?",
  "Data flow and contracts between files",
  [("Formatting inside each file", "That's local and better handled per file."),
   ("Variable names within single functions", "Local issue."),
   ("Comment spelling", "Not a cross-file concern.")],
  "The integration pass looks across files for issues local passes can't see.", ["bea"], 1)
q("1.6", "s5", "A nightly job reviews each changed file, then a cross-file pass, then writes a summary. Which pattern is this?",
  "Prompt chaining",
  [("Dynamic decomposition", "The steps are fixed in advance."),
   ("Routing", "Nothing is classified into different paths."),
   ("Parallel voting", "The same task isn't run several times to compare.")],
  "A fixed sequence of steps is a prompt chain.", ["bea"], 2)
q("1.6", "s4", "Why does splitting a large review help?",
  "Each pass can focus on less material, so fewer issues are missed",
  [("It always uses fewer tokens in total", "More passes can use more tokens."),
   ("It removes the need for a human reviewer", "It improves quality but doesn't replace review policy."),
   ("It guarantees no false positives", "No design guarantees that.")],
  "Focused calls generally perform better on multi-aspect tasks.", ["bea"], 2)
q("1.6", "s4", "An agent's plan for a migration assumed one config format, then found three. What should happen?",
  "Update the plan to handle the formats it discovered",
  [("Ignore the other two formats", "Leaves the migration broken."),
   ("Stop and mark the task failed", "The finding is useful; adapt."),
   ("Convert all three into the first format by hand first", "That's a possible step, but deciding comes from updating the plan.")],
  "Plans should adapt as dependencies are discovered.", ["bea"], 2)
q("1.6", "s4", "Which is the strongest reason not to use one giant prompt for an open-ended investigation?",
  "You can't know the right steps until you see early results",
  [("Giant prompts are rejected by the API", "Size limits aren't the main reason."),
   ("Claude can't read long prompts", "Claude handles long prompts."),
   ("It makes caching impossible", "Caching isn't the core issue.")],
  "Open-ended work needs steps chosen as findings arrive.", ["bea"], 2)

# ---- 1.7 sessions (11)
q("1.7", "s2", "You named a Claude Code session \"auth-audit\" yesterday. How do you return to it from the shell?",
  "claude --resume auth-audit",
  [("claude --continue auth-audit", "--continue resumes the most recent session, not by name."),
   ("claude --fork auth-audit", "That isn't how you resume by name."),
   ("claude -p auth-audit", "-p runs a new non-interactive prompt.")],
  "Named sessions resume with claude --resume <name>.", ["cli_sessions"], 1)
q("1.7", "s2", "Overnight, teammates refactored two files your session had analyzed. You resume the session. What should you do first?",
  "Tell Claude which files changed so it re-reads them",
  [("Nothing; Claude notices changes automatically", "The session holds old tool results; Claude may trust stale reads."),
   ("Delete the session and analyze everything from scratch", "Often wasteful when most context is still valid."),
   ("Fork the session", "Forking copies the same stale context.")],
  "Point a resumed session at specific changes for targeted re-analysis.", ["sessions"], 2)
q("1.7", "s2", "Most of a session's earlier tool results are now out of date after a big rebase. What's more reliable?",
  "Start a new session with a short structured summary of what still holds",
  [("Resume and hope Claude spots the stale parts", "Stale results lead to wrong conclusions."),
   ("Fork the old session", "The fork inherits the stale context."),
   ("Compact the old session", "Compaction summarizes stale information too.")],
  "Fresh session plus summary beats resuming with stale tool results.", ["sessions"], 2)
q("1.7", "s4", "In the Agent SDK, what does fork_session=True do when resuming?",
  "Creates a new session from a copy of the history and leaves the original unchanged",
  [("Deletes the original after copying it", "The original stays."),
   ("Branches the files on disk as well as the conversation", "Sessions branch conversation, not files."),
   ("Runs the original and the copy in parallel automatically", "It creates a branch; you decide what runs.")],
  "Forks are independent branches with their own IDs.", ["sessions"], 2)
q("1.7", "s4", "A forked agent edits files during its experiment. What happens to those edits?",
  "They're real changes on disk, visible to any session in that folder",
  [("They're isolated to the fork and vanish if you abandon it", "Sessions don't snapshot the filesystem."),
   ("They're reverted automatically when the fork ends", "No automatic revert."),
   ("They're stored only in the session file", "Edits go to the real files.")],
  "The docs: sessions persist the conversation, not the filesystem; use file checkpointing to revert.", ["sessions"], 3)
q("1.7", "s4", "Which SDK option resumes the most recent session in the current directory without an ID?",
  "continue",
  [("resume", "resume needs a session ID."),
   ("fork_session", "That branches a session you're resuming."),
   ("max_turns", "That limits turns.")],
  "continue picks the most recent session; resume takes an ID.", ["sessions"], 2)
q("1.7", "s4", "You want to compare two testing strategies starting from one codebase analysis. What's the cleanest approach?",
  "Fork the analysis session twice, one fork per strategy",
  [("Resume the session and try both strategies in turn", "The second strategy would be influenced by the first."),
   ("Start two new sessions and redo the analysis", "Wasteful duplication."),
   ("Ask for both strategies in one reply", "Mixes them instead of exploring each fully.")],
  "Forks share a baseline and diverge independently.", ["sessions"], 1)
q("1.7", "s2", "When is resuming a session the right call?",
  "When the earlier context is still mostly accurate",
  [("When most files have changed since the last run", "Then start fresh with a summary."),
   ("When you want to try two alternatives in parallel", "That's forking."),
   ("When the session hit an error you can't diagnose", "Resuming may repeat the problem; investigate first.")],
  "Resume when prior context is valid; start fresh when it's stale.", ["sessions"], 1)
q("1.7", "s2", "How can you name a Claude Code session while you're in it?",
  "Use /rename with the new name",
  [("Use /compact with a name", "/compact summarizes context."),
   ("Edit CLAUDE.md", "That changes instructions, not the session name."),
   ("Use --resume inside the session", "--resume is a launch flag.")],
  "/rename names the current session; claude -n names it at start.", ["cli_sessions"], 1)
q("1.7", "s4", "A run ended with error_max_turns. You want to let it finish. What's sensible?",
  "Resume the same session with a higher turn limit",
  [("Start a new session with the same prompt", "Loses the progress made."),
   ("Fork and lower the limit", "Lowering makes it worse."),
   ("Delete the session file", "Destroys the work.")],
  "The sessions docs list recovering from a limit as a reason to resume.", ["sessions"], 2)
q("1.7", "s4", "Why might you capture the session ID from the result message?",
  "To resume or fork that exact session later",
  [("To pass it to subagents as their memory", "Subagents don't read the parent's session that way."),
   ("To lower the run's cost", "IDs don't affect cost."),
   ("To skip permission prompts", "IDs aren't permissions.")],
  "resume and fork need the session ID.", ["sessions"], 1)

# ---- length balancing: reword options so the correct one isn't usually the longest
from qhelp import fix
F = lambda i, o, n: fix(B, i, o, n)
F("c1.1-004", "Code calls three prompts in a fixed order, each using the last one's output", "Code calls three prompts in a fixed order, each one using the previous prompt's output as its input")
F("c1.1-005", "Because the API rejects requests that contain no new user text", "Because the Messages API rejects any follow-up request that contains no new user-written text")
F("c1.1-008", "Running every tool Claude requests, then calling Claude again", "Running every tool Claude requests in a reply, then calling Claude again with all the results")
F("c1.1-010", "Ask Claude to list all steps first, then run them without feedback", "Ask Claude to list every step up front, then run all of them without sending results back")
F("c1.2-001", "The synthesis subagent dropped findings during summarization", "The synthesis subagent dropped the music and film findings while it was summarizing")
F("c1.2-004", "Have the synthesis agent remove duplicates at the end", "Have the synthesis agent remove the duplicate sources at the end of the run")
F("c1.2-007", "Better results only on single, narrow factual questions", "Better results, but only on single, narrow factual questions with one answer")
F("c1.2-008", "Running a specific web search with a given query", "Running a specific web search with the query it was handed and returning results")
F("c1.3-002", "The search subagent should have written citations into a shared memory", "The search subagent should have written its citations into a memory store shared by all subagents")
F("c1.3-004", "Prose takes more tokens than JSON in every case", "Prose always takes more tokens than the same findings written as JSON")
F("c1.3-012", "Look for the word \"subagent\" in Claude's text", "Look for the word \"subagent\" anywhere in the text of Claude's reply")
F("c1.4-004", "Handle the first issue and ask the customer to write again for the others", "Handle the first issue now and ask the customer to open new tickets for the other two")
F("c1.4-005", "A tool description saying \"call get_customer first\"", "A refund tool description that says \"always call get_customer before this tool\"")
F("c1.4-011", "Tell the customer to contact a manager themselves", "Tell the customer to phone the store and ask a manager to approve it themselves")
F("c1.5-003", "It throws away the tool's result after it runs", "It lets the tool run, then throws away the result before Claude sees it")
F("c1.5-004", "Claude Code refuses all Bash commands while the hook exists", "Claude Code refuses all Bash commands for as long as the hook is configured")
F("c1.5-005", "Prompts are more reliable because Claude reads them every turn", "Prompts are more reliable, because Claude rereads them on every single turn")
F("c1.5-007", "In Claude's reasoning, guided by a lookup table in the prompt", "In Claude's own reasoning, guided by a lookup table of the codes placed in the system prompt")
F("c1.5-008", "Yes; each hook's code is added to the system prompt", "Yes; each registered hook's code is added to the system prompt at session start")
F("c1.6-002", "Finding the root cause of an intermittent production bug", "Finding the root cause of an intermittent production bug that appears only under load")
F("c1.6-004", "When every input follows the same template", "When every input follows the same template and the steps never change")
F("c1.6-006", "Continue the original plan unchanged", "Continue the original plan unchanged to stay on schedule")
F("c1.6-009", "It removes the need for a human reviewer", "It removes the need for a human reviewer to approve the PR afterward")
F("c1.7-005", "They're isolated to the fork and vanish if you abandon it", "They're isolated to the fork's own copy of the folder and vanish if you abandon the fork")
F("c1.7-007", "Resume the session and try both strategies in turn", "Resume the analysis session and try both strategies there, one after the other")
F("c1.7-008", "When you want to try two alternatives in parallel", "When you want to try two different alternatives in parallel from one point")
F("c1.7-010", "Start a new session with the same prompt", "Start a new session with the same prompt and a higher limit")
F("c1.7-011", "To pass it to subagents as their memory", "To pass it to every subagent so they can read the parent's memory")
F("c1.3-007", "An instruction in its prompt saying \"don't edit files\"", "An instruction in its system prompt saying \"never edit or create any files\"")
F("c1.2-003", "Run the subagents in parallel to make the full pipeline faster", "Run all four subagents in parallel so the full pipeline finishes faster for simple questions")
F("c1.4-001", "Add \"ALWAYS verify first\" in capitals to the system prompt", "Add \"ALWAYS verify the customer first\" in capitals at the top of the system prompt")
F("c1.1-012", "End the loop and show Claude's text to the user", "End the loop right away and show whatever text Claude wrote to the user")
F("c1.3-010", "Start two fresh subagents with no context", "Start two fresh subagents with no context and let each one redo the analysis")
F("c1.3-003", "Start one per turn and tell each to hurry", "Start one subagent per turn and tell each one to finish quickly")
F("c1.7-003", "Resume and hope Claude spots the stale parts", "Resume the old session and trust Claude to notice which tool results went stale")
F("c1.6-011", "Giant prompts are rejected by the API", "Giant prompts are rejected by the API once they pass a fixed size")
F("c1.6-005", "Lower cost by skipping the model for some steps", "Lower cost, by skipping the model entirely for some of the steps in the chain")
F("c1.5-010", "The tool's description text", "The text of the tool's description field")
F("c1.4-007", "The disputed amount and dates", "The disputed amount and the dates of both charges")
F("c1.1-006", "Replace the stop_reason check with a cap of 5 iterations", "Replace the stop_reason check with a fixed cap of 5 iterations for every request")
from qhelp import fixwhy
fixwhy(B, "c1.6-007", "Local issue.", "A naming issue inside one function is local, so the per-file pass handles it.")
