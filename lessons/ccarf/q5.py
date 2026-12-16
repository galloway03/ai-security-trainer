"""CCAR-F Domain 5 questions (45): Context Management & Reliability."""
from qhelp import Bank, fix
B = Bank("D5"); q = B.q

# ---- 5.1 conversation context (8)
q("5.1", "s1", "After a long chat, the agent offers a $40 refund, though the customer agreed to $47.20 earlier. Summaries replaced older turns. What prevents this?",
  "A case-facts block with amounts and dates, sent with every request",
  [("Summarizing more often so each summary is shorter and fresher", "More summarizing loses more detail, not less."),
   ("A bigger context window so summaries are never needed at all", "Not always available, and position effects remain in long inputs."),
   ("Asking the customer to repeat the amount before each refund", "Shifts the burden onto the customer and still relies on memory.")],
  "Keep transactional facts outside lossy summaries.", [], 1)
q("5.1", "s1", "Order lookups return 40 fields, but returns need only 5. Context fills fast. What's the fix?",
  "Trim tool results to the relevant fields first",
  [("Ask Claude to ignore the irrelevant fields while it reasons", "Ignored fields still consume tokens in context."),
   ("Call the lookup less often and estimate values between calls", "Estimating values risks wrong answers to customers."),
   ("Compress all 40 fields into one long string per order", "Same tokens, and harder for Claude to read.")],
  "Trim verbose outputs before they accumulate.", ["loop"], 1)
q("5.1", "s3", "A synthesis input lists 30 findings; those in the middle are often missed. What's the best mitigation?",
  "Put a key-findings summary first and use clear section headers",
  [("Shuffle the findings randomly on every run", "Randomizing doesn't fix neglect of the middle; it just moves which findings are missed."),
   ("Remove the middle third of the findings to shorten the input", "Throws away data instead of making it easier to use."),
   ("Repeat the final finding three times for emphasis", "Emphasizing the end does nothing for findings in the middle.")],
  "Research shows models handle the start and end of long inputs best.", ["lost"], 2)
q("5.1", "s1", "Why must each API request include the earlier conversation?",
  "The API is stateless; Claude only sees what you send",
  [("To trigger prompt caching discounts on every turn", "Caching can be a side benefit but isn't the reason history is needed."),
   ("Because the API rejects requests shorter than the previous one", "There's no such rule in the Messages API."),
   ("So Claude can update its long-term memory of the user", "The Messages API doesn't store memory between calls.")],
  "Coherence depends on sending the full history each time.", ["tooluse"], 2)
q("5.1", "s1", "A customer has three open issues in one chat. How should their details be kept?",
  "In a separate structured layer per issue: order ID, amount, status",
  [("Only in the running summary of the conversation", "Summaries blur IDs and amounts over time."),
   ("Only in Claude's reasoning from the most recent turn", "Earlier details drop out as the chat grows."),
   ("In the final reply to the customer, written at the end", "Too late to help the agent along the way.")],
  "Persist structured issue data for multi-issue sessions.", [], 2)
q("5.1", "s4", "Besides the conversation itself, what else takes up Claude's context?",
  "Tool definitions, the system prompt and CLAUDE.md",
  [("The model's weights, loaded fresh for each request", "Weights aren't part of the context window."),
   ("The API key and request headers sent with each call", "Credentials aren't added to the model's context."),
   ("Nothing else; only user and assistant messages count", "System prompt, CLAUDE.md and tool definitions all use context.")],
  "The agent loop docs list these as context consumers.", ["loop"], 2)
q("5.1", "s3", "Downstream agents have small context budgets, but upstream agents return long reasoning. What change helps?",
  "Have upstream agents return key facts, citations and relevance scores",
  [("Pass the full reasoning but tell downstream agents to skim it", "Skimming doesn't reduce the tokens consumed."),
   ("Drop the citations from upstream output to save space", "Saves little and destroys provenance."),
   ("Merge every agent into one so nothing needs passing", "Loses the isolation and focus that delegation gives.")],
  "Structured outputs fit limited downstream budgets.", [], 2)
q("5.1", "s1", "Which detail is most at risk when a conversation is summarized again and again?",
  "\"Refund $47.20 by Friday\"",
  [("\"The customer has been polite throughout the chat\"", "Tone survives summaries well and matters less."),
   ("\"The customer would rather be contacted by email than phone\"", "Worth keeping, but preferences blur less than exact figures."),
   ("\"The customer's problem is about a delayed shipment\"", "The topic usually survives summarization.")],
  "Exact numbers, dates and promises blur first.", [], 1)

# ---- 5.2 escalation (8)
q("5.2", "s1", "A customer writes \"I want to talk to a human.\" The issue looks simple. What should the agent do?",
  "Escalate right away",
  [("Investigate first, then offer escalation if the fix fails", "Ignores an explicit request for a person."),
   ("Explain that the agent can solve it faster than a person", "Overrides the customer's stated choice."),
   ("Ask why they want a human before deciding what to do", "Delays an explicit request.")],
  "Honor explicit requests for a human immediately.", [], 1)
q("5.2", "s1", "A customer is clearly annoyed but hasn't asked for a human. The fix is simple. What's best?",
  "Acknowledge it and offer to fix it; escalate if they ask again",
  [("Escalate immediately because the customer sounds upset", "Sentiment alone isn't an escalation trigger."),
   ("Ignore the frustration and quietly fix the problem", "Skips the acknowledgement the customer needs."),
   ("Ask the customer to calm down before continuing the chat", "Dismissive and unhelpful.")],
  "Offer to resolve; escalate if they repeat the request.", [], 2)
q("5.2", "s1", "A customer asks to match a competitor's price. Policy covers only price drops on your own site. What should the agent do?",
  "Escalate, because policy doesn't cover this case",
  [("Approve the match to keep the customer happy", "The agent has no authority to invent policy."),
   ("Refuse, since competitor matching isn't in the policy", "Silence isn't a prohibition; a person should decide."),
   ("Apply the own-site rule to the competitor's price", "Stretches a policy to a case it doesn't address.")],
  "Policy gaps go to humans.", [], 2)
q("5.2", "s1", "get_customer returns three accounts named \"J. Lee\". What should the agent do?",
  "Ask for another identifier, such as email or order number",
  [("Pick the account that was active most recently", "A heuristic guess risks acting on the wrong account."),
   ("Pick the account with the largest number of orders", "Same risk of choosing the wrong person."),
   ("Apply the request to all three matching accounts", "Would change accounts belonging to other people.")],
  "Multiple matches need clarification, not heuristics.", [], 1)
q("5.2", "s1", "Why are sentiment scores poor escalation triggers?",
  "They don't track how hard the case actually is",
  [("They cost too much to compute on every message", "Cost isn't the problem the guide identifies."),
   ("Claude has no way to detect sentiment in text", "It can; sentiment is just the wrong signal."),
   ("The MCP specification forbids sentiment-based routing", "No such rule exists.")],
  "Sentiment and self-rated confidence are unreliable proxies for complexity.", [], 2)
q("5.2", "s1", "How should escalation rules be added to the agent?",
  "Explicit criteria plus a few escalate-or-resolve examples",
  [("A single line saying \"use your judgment about escalating\"", "Too vague to apply consistently."),
   ("A threshold on the model's self-reported confidence", "Self-reported confidence is an unreliable proxy."),
   ("A rule to escalate every conversation that passes ten turns", "Arbitrary; long chats aren't necessarily hard.")],
  "Explicit criteria with examples make the boundary clear.", ["examples"], 2)
q("5.2", "s1", "The agent has tried three approaches and can't make progress. What's appropriate?",
  "Escalate with a summary of what was tried",
  [("Keep trying new approaches until something works", "Wastes the customer's time with no end in sight."),
   ("Tell the customer that nothing can be done", "A person may well be able to resolve it."),
   ("Close the ticket as resolved to end the conversation", "Misreports the outcome.")],
  "Inability to make progress is an escalation trigger.", [], 1)
q("5.2", "s1", "Which of these is NOT one of the guide's escalation triggers?",
  "The case involves several steps",
  [("The customer asks to speak to a person", "That is a trigger."),
   ("Policy is silent or unclear on the request", "That is a trigger."),
   ("The agent can't make meaningful progress", "That is a trigger.")],
  "Complexity alone isn't a trigger; policy gaps and explicit requests are.", [], 2)

# ---- 5.3 error propagation (8)
q("5.3", "s3", "A search subagent times out and returns [] marked as success. What goes wrong?",
  "The coordinator thinks no sources exist and won't flag a gap",
  [("Nothing; an empty list is a safe default after a failure", "It hides a real failure from the coordinator."),
   ("The coordinator keeps retrying the search forever", "It doesn't know there was a failure to retry."),
   ("The API rejects the empty list as invalid output", "Empty lists are valid; that's what makes this dangerous.")],
  "Silently suppressing errors is an anti-pattern.", [], 1)
q("5.3", "s3", "One of six sources fails. What should the coordinator do?",
  "Continue with the rest and note the gap in the report",
  [("Abort the report until every source is available", "One failure shouldn't end the whole workflow."),
   ("Leave the failure out so the report looks complete", "Misleads readers about coverage."),
   ("Re-run all six sources from scratch", "Repeats five successful searches for no reason.")],
  "Proceed with partial results and annotate coverage.", [], 1)
q("5.3", "s3", "Which error report gives the coordinator the most to work with?",
  "{type: timeout, query: \"AI in film\", partial: 2 items, alternatives: news archive}",
  [("\"search unavailable\", returned as plain text in the result", "Hides what failed and what's left."),
   ("{status: \"error\", retry: true}, with no other fields", "No detail on what was attempted or found."),
   ("An empty list of findings with status success", "Hides the failure entirely.")],
  "Structured context enables recovery decisions.", [], 1)
q("5.3", "s3", "A search ran fine and found no matching articles. How should it be reported?",
  "As a successful search with zero results",
  [("As a timeout, so the coordinator tries again", "Misreports a successful search as a failure."),
   ("As a permission error, since nothing was accessible", "Access wasn't the problem."),
   ("Not at all; leave it out of the results", "The coordinator needs to know the search happened.")],
  "Valid empty results differ from access failures.", ["mcp_tools"], 1)
q("5.3", "s3", "Where should a brief, transient network blip be handled?",
  "Inside the subagent, with a local retry",
  [("By the end user, who is shown the error and asked to retry", "Pushes a recoverable problem too far up."),
   ("By aborting the whole workflow to be safe", "An overreaction to a temporary failure."),
   ("By the synthesis agent, which re-requests the data", "Synthesis combines results; it doesn't fetch them.")],
  "Recover locally; propagate only what you can't resolve.", [], 2)
q("5.3", "s3", "What should a final research report include when some topics lack sources?",
  "Coverage notes showing well-supported findings and gaps",
  [("Nothing extra; readers can assume there are gaps", "Readers can't tell what's solid and what's missing."),
   ("Filler text on those topics from general knowledge", "Adds unsourced claims."),
   ("A refusal to publish anything until all topics are covered", "Partial results still have value.")],
  "Annotate coverage so readers know what's solid.", [], 1)
q("5.3", "s3", "Which two behaviors does the guide call anti-patterns?",
  "Hiding errors as empty success, and stopping everything over one failure",
  [("Retrying transient errors locally, and logging each failure", "Both are good practice."),
   ("Returning partial results, and suggesting alternative sources", "Both are good practice."),
   ("Annotating coverage gaps, and continuing with what's available", "Both are good practice.")],
  "Both extremes block good recovery.", [], 2)
q("5.3", "s3", "Why is \"search unavailable\" a poor error message for a coordinator?",
  "It hides the query, failure type and partial results",
  [("It's longer than the coordinator can process in one turn", "It's very short; the problem is missing detail."),
   ("It uses wording the MCP spec doesn't allow in errors", "No such rule."),
   ("It triggers the coordinator's escalation policy automatically", "Nothing in the message does that.")],
  "Generic statuses hide context the coordinator needs.", [], 1)

# ---- 5.4 large codebase exploration (7)
q("5.4", "s2", "Hours into exploring a legacy codebase, Claude starts describing \"typical patterns\" instead of the classes it found. What's happening?",
  "Context degradation in a long session",
  [("Teammates changed the codebase while the session ran", "Not the usual cause of drifting, generic answers."),
   ("Claude has run out of tool calls for the session", "There's no such limit causing this symptom."),
   ("The project CLAUDE.md file was deleted mid-session", "Unrelated to forgetting specific classes.")],
  "Inconsistent, generic answers signal context degradation.", [], 1)
q("5.4", "s2", "Which habit best counters context degradation during exploration?",
  "Keeping a scratchpad file of key findings",
  [("Telling Claude to try harder to remember earlier findings", "There's no mechanism behind \"remember harder\"."),
   ("Re-reading every file in the repo once an hour", "Fills the context even faster."),
   ("Turning off subagents so everything stays in one place", "Removes a tool that keeps context lean.")],
  "Scratchpad files persist findings across context limits.", [], 1)
q("5.4", "s2", "You need \"all test files\" and \"refund flow dependencies\" found without bloating the main session. What do you do?",
  "Spawn a subagent for each question and keep their summaries",
  [("Run both searches in the main session one after another", "Floods the main context with discovery output."),
   ("Skip the searches and work from the directory names", "Misses information you need."),
   ("Paste the whole repository into the prompt at once", "Overwhelms the context window.")],
  "Subagents isolate verbose exploration.", ["loop"], 1)
q("5.4", "s2", "Phase one of an exploration is done. What should the next phase's subagents get?",
  "A summary of phase one's key findings",
  [("Nothing, so each subagent starts without bias", "They'd redo work phase one already finished."),
   ("The complete phase-one transcript, word for word", "Far more context than they need."),
   ("Only the list of files phase one opened", "Loses what was learned from those files.")],
  "Inject summaries into the next phase's starting context.", [], 2)
q("5.4", "s3", "A multi-agent run crashes halfway. How can it resume without starting over?",
  "Agents save state to a known place; the coordinator reloads a manifest",
  [("Re-run the whole job from the beginning", "Throws away completed work."),
   ("Rely on each agent remembering what it had finished", "Agents don't keep memory across runs."),
   ("Ask the user to describe how far the job got", "Unreliable and slow.")],
  "Structured state exports enable crash recovery.", [], 2)
q("5.4", "s2", "Context is filling with verbose discovery output mid-session. Which command helps?",
  "/compact",
  [("/rename, to start a fresh name for the session", "Renaming doesn't free any context."),
   ("/permissions, to block further discovery commands", "Manages rules; doesn't reduce what's already in context."),
   ("/mcp, to disconnect servers that produced the output", "Doesn't remove output already in context.")],
  "/compact summarizes the conversation to free context.", ["commands"], 1)
q("5.4", "s2", "Why does delegating exploration to subagents keep the main context lean?",
  "Only the subagent's final summary returns",
  [("Subagents share and compress the main context window", "Each subagent has its own context."),
   ("Subagents don't use any tokens at all", "They use tokens in their own context."),
   ("The main agent is blocked from reading files afterward", "It can still read files when needed.")],
  "A subagent returns only its final response.", ["loop", "subagents"], 2)

# ---- 5.5 human review and confidence (7)
q("5.5", "s6", "Extraction is 97% accurate overall. Why might removing human review still be risky?",
  "One document type or field may be far less accurate",
  [("97% is below any threshold a business would accept", "Whether 97% is enough depends on the use case."),
   ("Extraction accuracy can't be measured reliably", "It can be measured against labeled data."),
   ("The MCP specification requires human review of extractions", "No such requirement exists.")],
  "Aggregate metrics can hide weak segments.", [], 1)
q("5.5", "s6", "How should you keep measuring error rates on high-confidence extractions?",
  "Sample them at random, stratified by document type",
  [("Review only the low-confidence extractions", "Never measures errors in the high-confidence set."),
   ("Trust them completely once confidence passes 0.9", "Errors there go unmeasured."),
   ("Review the first ten processed each morning", "Neither random nor stratified, so it's biased.")],
  "Stratified random sampling measures error rates and finds new patterns.", [], 2)
q("5.5", "s6", "What makes a model's field-level confidence scores useful for routing?",
  "Calibrating them against a labeled validation set",
  [("Asking the model to be honest when it reports confidence", "Instructions don't calibrate the numbers."),
   ("Using a fixed threshold of 0.9 for every field", "An uncalibrated threshold may mean different things per field."),
   ("Averaging confidence across all fields in a document", "Hides the fields that are weak.")],
  "Calibration ties scores to real accuracy.", [], 2)
q("5.5", "s6", "Reviewers can check only 200 documents a day. Which go first?",
  "Low-confidence or conflicting extractions",
  [("The newest documents received that day", "Recency doesn't indicate risk."),
   ("The longest documents in the queue", "Length doesn't indicate risk."),
   ("A random 200, regardless of confidence", "Spends scarce review time on low-risk items.")],
  "Prioritize limited reviewer capacity by risk.", [], 1)
q("5.5", "s6", "Before reducing human review, what should you check?",
  "Accuracy for each document type and field",
  [("The overall accuracy across all documents", "Can hide weak segments."),
   ("The model's average self-reported confidence", "Uncalibrated and can mislead."),
   ("How fast the pipeline processes each document", "Speed says nothing about correctness.")],
  "Validate by segment before automating.", [], 1)
q("5.5", "s6", "Handwritten forms show 71% accuracy; everything else is 98%. What's sensible?",
  "Keep human review for handwritten forms",
  [("Drop review everywhere, since the average is high", "Leaves the weak segment unchecked."),
   ("Stop processing every type of form", "Throws away the segments that work well."),
   ("Tell the model to try harder on handwriting", "An instruction isn't a quality control.")],
  "Route weak segments to people.", [], 1)
q("5.5", "s6", "Why keep sampling segments that already perform well?",
  "To catch new kinds of errors as documents change",
  [("To slow the pipeline down to match reviewer capacity", "That isn't the purpose of sampling."),
   ("Because random sampling costs nothing to run", "It uses reviewer time."),
   ("To retrain the model on the sampled documents each night", "Sampling here is for measurement.")],
  "Ongoing sampling detects novel error patterns.", [], 2)

# ---- 5.6 provenance (7)
q("5.6", "s3", "Two credible sources report 34% and 51% for the same statistic. What should the synthesis do?",
  "Report both with sources and mark the figure as contested",
  [("Average them and report 42.5% as the best estimate", "Invents a number neither source reported."),
   ("Report the higher figure, since it's more striking", "Arbitrary and hides the disagreement."),
   ("Leave the statistic out to avoid confusing readers", "Loses relevant information.")],
  "Annotate conflicts with attribution.", ["research"], 1)
q("5.6", "s3", "Source citations disappear after the summarization step. What's the fix?",
  "Pass claim-source mappings that synthesis must keep",
  [("Ask the synthesis agent to remember where claims came from", "There's no reliable mechanism for that."),
   ("Add sources back at the end from the coordinator's memory", "Unreliable and error-prone."),
   ("Skip summarization and pass every raw document forward", "Often impractical within context limits.")],
  "Structured claim-source data preserves provenance.", ["research"], 1)
q("5.6", "s3", "A 2023 figure and a 2026 figure differ, and the report calls it a contradiction. What was missing?",
  "Publication or collection dates in the subagent output",
  [("A larger context window for the synthesis agent", "Context size doesn't explain the mix-up."),
   ("A third source to decide which figure is right", "Dates explain the difference without a tiebreak."),
   ("Rounding both figures so they look closer", "Hides a real change over time.")],
  "Dates prevent differences over time being read as conflicts.", [], 2)
q("5.6", "s3", "How should a research report be structured when findings vary in certainty?",
  "Separate well-established findings from contested ones",
  [("Present every finding together in one list", "Readers can't tell what's settled."),
   ("Show only the well-established findings", "Drops contested but relevant findings."),
   ("Sort all findings alphabetically by topic", "Ordering doesn't show certainty.")],
  "Explicit sections help readers judge certainty.", [], 1)
q("5.6", "s3", "What should a subagent return for each finding?",
  "Claim, evidence excerpt, source and date",
  [("The claim on its own, written as a sentence", "No way to trace it to a source."),
   ("The source URL on its own, with no claim", "Doesn't say what the source supports."),
   ("A paragraph summary of everything it read", "Loses the link between each claim and its source.")],
  "Structured findings preserve attribution.", [], 1)
q("5.6", "s3", "Who should decide how to reconcile conflicting values found during document analysis?",
  "The coordinator, after analysis flags them",
  [("The analysis subagent, by silently keeping one value", "Hides the conflict from everyone downstream."),
   ("The report writer, by rounding the values together", "Distorts the data."),
   ("Nobody; conflicting values are simply dropped", "Loses information.")],
  "Analysis annotates; the coordinator reconciles before synthesis.", [], 2)
q("5.6", "s3", "How should a report present quarterly revenue figures and news commentary?",
  "Revenue as a table; news as prose",
  [("Both as bullet lists, for a consistent look", "Ignores what suits each content type."),
   ("Both as prose paragraphs, for readability", "Financial figures read better in tables."),
   ("Both as tables, for easy comparison", "Narrative news reads poorly as a table.")],
  "Render each content type appropriately.", [], 1)

F = lambda i, o, n: fix(B, i, o, n)
from qhelp import fixwhy
fixwhy(B, "c5.3-008", "No such rule.", "There's no rule against that wording in the MCP spec.")
