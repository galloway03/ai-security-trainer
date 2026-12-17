"""CCAR-F Domain 5 lessons: Context Management & Reliability (15%). Checked against the sources in sources.py."""
from sources import S, GUIDE_REF
G = [GUIDE_REF]
L = {}

L["5.1"] = {
 "summary": "Long conversations lose detail. Keep key facts in a fixed block, trim tool output, and put what matters at the start or end.",
 "points": [
  "Summaries blur numbers, dates and promises. Keep a \"case facts\" block (amounts, dates, order IDs, statuses) outside the summarized history and send it every time.",
  "Tool results pile up. Keep only the fields you need (5 of 40, say) before they enter context.",
  "Models use information at the start and end of a long input best and can miss the middle. Put a key-findings summary first and use clear section headers.",
  "Tool definitions also take context, and sliding windows drop older turns, so decide what must always be kept.",
 ],
 "traps": [
  "Summarizing \"customer wants a partial refund\" when they said \"$47.20 by Friday\".",
  "Passing whole API responses through every turn.",
 ],
 "tip": "Facts that must survive go in a structured block, not in the running summary.",
 "references": G,
 "sections": [{"title": "Position matters",
   "body": "Liu et al. (\"Lost in the Middle\") found that models do best when relevant information is near the start or end of the input, and worse when it sits in the middle of a long context. In Claude Code, the agent loop docs note that context accumulates every turn and that large tool outputs can use thousands of tokens at once."}],
 "examples": [{"title": "The refund amount that vanished",
   "scenario": "After 30 turns and two compactions, the agent offers a $40 refund. The customer had agreed to $47.20 earlier. A case-facts block sent with every request would have kept the number exact.",
   "takeaway": "Keep transactional facts out of lossy summaries."}],
 "terms": [{"term": "Case facts block", "definition": "A structured list of key facts sent with every request, separate from the conversation summary."},
           {"term": "Lost in the middle", "definition": "The finding that models miss information placed in the middle of long inputs more often."}],
 "check": [{"q": "An order lookup returns 40 fields; the task needs 5. What should happen?", "a": "Trim the result to the 5 relevant fields before it goes into context."}],
 "sources": [S["lost"], S["loop"]],
}

L["5.2"] = {
 "summary": "Escalate when the customer asks for a person, when policy doesn't cover the case, or when you can't make progress. Not because they sound upset.",
 "points": [
  "If a customer explicitly asks for a human, hand off right away; don't investigate first.",
  "If they're frustrated but the fix is simple and within your abilities, acknowledge it and offer to fix it. Escalate if they ask again.",
  "Escalate when policy is silent or unclear, such as a competitor price match when policy only covers your own prices.",
  "Several customers match? Ask for another identifier. Don't guess.",
 ],
 "traps": [
  "Escalating based on sentiment scores or the model's self-rated confidence. Neither tracks how hard the case really is.",
  "Picking the most recent account when a search returns three matches.",
 ],
 "tip": "Explicit request for a human: escalate now. Policy gap: escalate. Just annoyed: offer to resolve.",
 "references": G,
 "sections": [{"title": "Write the criteria down",
   "body": "Put explicit escalation rules in the system prompt, with a few examples of escalate-versus-resolve decisions. Examples are one of the most reliable ways to steer Claude's behavior on borderline cases."}],
 "examples": [{"title": "Price match",
   "scenario": "A customer asks to match a competitor's price. Policy covers only price drops on your own site. The agent shouldn't invent a rule either way; it escalates with a short summary.",
   "takeaway": "Policy gaps go to humans."}],
 "terms": [{"term": "Escalation trigger", "definition": "A defined condition that sends a case to a human."}],
 "check": [{"q": "A customer says \"Get me a real person.\" The issue looks easy. What should the agent do?", "a": "Escalate immediately, honoring the request."}],
 "sources": [S["examples"]],
}

L["5.3"] = {
 "summary": "When a subagent fails, it should say what failed, what it tried, and what it has. Neither hide errors nor stop everything.",
 "points": [
  "Good error context: failure type, the query attempted, partial results, and possible alternatives.",
  "Separate access failures (a timeout) from valid empty results (searched fine, found nothing).",
  "\"Search unavailable\" hides what the coordinator needs to decide its next step.",
  "Two anti-patterns: returning empty results as success, and killing the whole workflow over one failure.",
 ],
 "traps": [
  "Converting a timeout into an empty list.",
  "Aborting a 10-source report because one source failed.",
 ],
 "tip": "Recover locally from transient errors; pass up only what you can't fix, with context.",
 "references": G,
 "sections": [{"title": "Annotate the gaps",
   "body": "When the coordinator continues with partial results, the final report should say which areas are well supported and which have gaps because a source was unavailable. Lab 4's starter code shows this. The MCP spec's own design, reporting tool failures in the result with isError so the model can see them, follows the same idea."}],
 "examples": [{"title": "A missing film section",
   "scenario": "The film-industry search times out. The coordinator gets a structured error with the query and no partial data, finishes the report on the other topics, and adds \"Film: not covered, source timed out\".",
   "takeaway": "Continue, and say what's missing."}],
 "terms": [{"term": "Coverage annotation", "definition": "A note in the output saying which topics are well supported and which have gaps."}],
 "check": [{"q": "Why is returning [] after a timeout harmful?", "a": "The coordinator thinks nothing exists and won't retry or flag the gap."}],
 "sources": [S["mcp_tools"], S["research"]],
}

L["5.4"] = {
 "summary": "In long codebase sessions, answers drift. Save findings to a scratchpad, hand exploration to subagents, and compact when needed.",
 "points": [
  "Signs of context trouble: inconsistent answers, and talk of \"typical patterns\" instead of the specific classes found earlier.",
  "A scratchpad file records key findings so later questions can rely on them.",
  "Subagents explore specific questions (\"find all test files\") and return summaries; the main agent keeps the big picture.",
  "For crash recovery, each agent writes its state to a known place and the coordinator reloads a manifest on resume. /compact summarizes a long session to free space.",
 ],
 "traps": [
  "Keeping one session going for hours of exploration with no notes.",
  "Starting the next phase's subagents without a summary of what the last phase found.",
 ],
 "tip": "Verbose discovery belongs in a subagent; durable findings belong in a file.",
 "references": G,
 "sections": [{"title": "Tools that help",
   "body": "The agent loop docs suggest subagents for subtasks because a subagent returns only its final response, so the main context grows by a summary, not a transcript. /compact frees space by summarizing the conversation, and you can pass focus instructions."}],
 "examples": [{"title": "Forgotten class names",
   "scenario": "Two hours into mapping a legacy codebase, Claude starts describing \"a typical service layer\" instead of the RefundOrchestrator class it found earlier. A findings.md file written along the way would have kept the specifics.",
   "takeaway": "Write findings down as you go."}],
 "terms": [{"term": "Scratchpad file", "definition": "A file where the agent records findings to reuse later in the session."},
           {"term": "/compact", "definition": "Claude Code command that summarizes the conversation to free context."}],
 "check": [{"q": "What should go into the prompts of next-phase subagents?", "a": "A summary of the key findings from the previous phase."}],
 "sources": [S["loop"], S["commands"]],
}

L["5.5"] = {
 "summary": "A high overall accuracy can hide weak spots. Check accuracy by document type and field before cutting human review.",
 "points": [
  "97% overall can mean 60% on one document type. Break results down by type and field.",
  "Keep sampling high-confidence results at random, stratified by type, to measure errors and spot new patterns.",
  "Field-level confidence scores help only once calibrated against a labeled validation set.",
  "Send low-confidence or conflicting extractions to people first; reviewer time is limited.",
 ],
 "traps": [
  "Turning off review for everything above a confidence threshold that was never calibrated.",
  "Reporting one aggregate accuracy number to justify automation.",
 ],
 "tip": "Before automating, ask: accurate for every document type and every field?",
 "references": G,
 "sections": [{"title": "Calibrate, then route",
   "body": "A model's confidence number means little until you compare it with real outcomes on labeled data. After calibration, set thresholds so reviewers see the risky cases, and keep a random sample of the rest under review so new failure patterns don't slip through."}],
 "examples": [{"title": "Handwritten forms",
   "scenario": "Extraction is 97% accurate overall, so the team plans to drop review. A breakdown shows handwritten forms at 71%. They keep review for that segment only.",
   "takeaway": "Segment before you automate."}],
 "terms": [{"term": "Stratified sampling", "definition": "Random sampling done separately within each group, such as each document type."}],
 "check": [{"q": "Why sample high-confidence results at all?", "a": "To measure their real error rate and catch new kinds of errors."}],
 "sources": [],
}

L["5.6"] = {
 "summary": "Keep every claim tied to its source and date through every step. Show conflicts; don't quietly pick a winner.",
 "points": [
  "Summaries drop sources unless claims and sources travel together as structured data (claim, source, excerpt, date).",
  "When credible sources disagree, report both values with attribution.",
  "Dates matter: two numbers from different years may both be right. Require publication or collection dates.",
  "Separate well-established findings from contested ones, and present each kind of content well: tables for financial data, prose for news.",
 ],
 "traps": [
  "Averaging two conflicting statistics.",
  "Calling a 2023 figure and a 2026 figure a contradiction without checking dates.",
 ],
 "tip": "If an option drops one source's number to make the report tidy, it's probably wrong.",
 "references": G,
 "sections": [{"title": "Provenance through the pipeline",
   "body": "Anthropic's research-system write-up describes passing findings to a dedicated citation step so claims stay linked to sources. The guide's approach is similar: subagents return claim-source mappings, the analysis step annotates conflicts, and the coordinator decides how to reconcile them before synthesis."}],
 "examples": [{"title": "Two adoption rates",
   "scenario": "One survey says 34% of studios use AI mastering (2026); another says 51% (2025). The report lists both with sources and dates, notes the different methods, and marks the figure as contested.",
   "takeaway": "Show the disagreement and its context."}],
 "terms": [{"term": "Claim-source mapping", "definition": "Structured data linking each claim to its source, excerpt and date."}],
 "check": [{"q": "Two good sources disagree. What should the synthesis do?", "a": "Report both values with sources (and dates), flagged as conflicting."}],
 "sources": [S["research"]],
}
