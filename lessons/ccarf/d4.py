"""CCAR-F Domain 4 lessons: Prompt Engineering & Structured Output (20%). Checked against the docs in sources.py."""
from sources import S, GUIDE_REF
G = [GUIDE_REF]
L = {}

L["4.1"] = {
 "summary": "Precise criteria cut false alarms. \"Be conservative\" doesn't; \"flag X, skip Y\" does.",
 "points": [
  "Say exactly what to report and what to skip: report bugs and security issues; skip minor style and patterns the codebase uses on purpose.",
  "\"Only report high-confidence findings\" rarely improves precision. Category rules do.",
  "A category full of false alarms makes developers distrust the accurate ones too.",
  "Define each severity level with a concrete code example so ratings stay consistent.",
 ],
 "traps": [
  "Fixing noise by telling Claude to be more careful.",
  "Keeping a noisy category switched on while you work on it. Pause it, fix the prompt, then bring it back.",
 ],
 "tip": "Look for the option that names categories and examples, not the one that asks for more caution.",
 "references": G,
 "sections": [{"title": "Explicit beats vague",
   "body": "Compare \"check that comments are accurate\" with \"flag a comment only when what it claims contradicts what the code does\". The second tells Claude exactly when to speak up. Anthropic's prompting guidance makes the same general point: the more precisely you explain what you want, the better the result."}],
 "examples": [{"title": "Style nits drowning bugs",
   "scenario": "An automated reviewer posts 40 comments per PR, mostly naming nits. Developers start ignoring all of them, including a real SQL injection. The team turns off the style category, writes clear report-or-skip rules, and adds severity examples.",
   "takeaway": "Trust depends on precision."}],
 "terms": [{"term": "False positive", "definition": "A finding that flags something that isn't actually a problem."}],
 "check": [{"q": "Why doesn't \"only report what you're sure of\" fix false positives?", "a": "It doesn't say what counts as a problem. Category rules with examples do."}],
 "sources": [S["examples"]],
}

L["4.2"] = {
 "summary": "A few well-chosen examples steer format and judgment better than more instructions, especially for borderline cases.",
 "points": [
  "Use 2 to 4 examples aimed at the ambiguous cases, and show why one action beat the plausible alternatives.",
  "Examples that show the exact output shape (location, issue, severity, fix) make results consistent.",
  "Examples of acceptable code next to real problems help Claude generalize instead of matching a fixed list.",
  "In extraction, examples covering different layouts (tables, prose, footnotes) reduce empty or invented fields.",
 ],
 "traps": [
  "Adding more rules when the output format keeps drifting. An example is usually the faster fix.",
  "Giving only easy examples. The value is in the hard, borderline ones.",
 ],
 "tip": "Inconsistent format or judgment on edge cases points to few-shot examples.",
 "references": G,
 "sections": [{"title": "What Anthropic's guidance says",
   "body": "The prompting docs describe examples as one of the most reliable ways to steer Claude's output format, tone and structure, noting that a few well-crafted examples (few-shot or multishot prompting) improve accuracy and consistency."}],
 "examples": [{"title": "Citations in two styles",
   "scenario": "Papers cite sources either inline or in a bibliography. Extraction often returns an empty citations list for bibliography-style papers. Adding one example of each style fixes it.",
   "takeaway": "Show each layout you expect."}],
 "terms": [{"term": "Few-shot prompting", "definition": "Including a small number of worked examples in the prompt."}],
 "check": [{"q": "How many examples does the guide suggest for ambiguous cases?", "a": "Two to four, targeted at the ambiguity and showing the reasoning."}],
 "sources": [S["examples"]],
}

L["4.3"] = {
 "summary": "Tool use with a JSON schema gives you structured data you can rely on. It fixes syntax, not meaning.",
 "points": [
  "Define an extraction tool whose input schema is the shape you want; read the data from the tool_use block.",
  "Strict tool use (strict: true) guarantees inputs match the schema. Structured outputs can also constrain a plain JSON reply.",
  "Schemas can't catch wrong meaning: totals that don't add up, or a value in the wrong field. You still validate.",
  "Make fields optional or nullable when the document may not have them; add \"other\" plus a detail field, and \"unclear\" where needed.",
 ],
 "traps": [
  "Making every field required. Claude may invent a value to fill it.",
  "Believing a valid schema means a correct answer.",
 ],
 "tip": "Guide answer for \"must return structured data\": tool use with a schema, often with tool_choice \"any\" or a named tool. Know that some current models reject forced tool choice.",
 "references": G,
 "sections": [{"title": "Forcing the extraction",
   "body": "The guide teaches tool_choice \"any\" when several extraction schemas exist and the document type is unknown, and a named tool to make extract_metadata run before enrichment. Current API docs say several newer models (including Opus 5.5 and Sonnet 5.5) return an error for \"any\" or a named tool, and suggest \"auto\" with strict tools or structured outputs there. Expect the guide's version on the exam."}],
 "examples": [{"title": "The invented PO number",
   "scenario": "Invoices sometimes have no purchase order number, but po_number is required. Claude fills in plausible-looking numbers. Making the field nullable lets it return null instead.",
   "takeaway": "Required fields for optional facts invite fabrication."}],
 "terms": [{"term": "Strict tool use", "definition": "strict: true on a tool definition; constrains Claude's tool inputs to match the schema."},
           {"term": "Nullable field", "definition": "A field that can be null when the information isn't present."}],
 "check": [{"q": "Strict schemas are on, yet line items don't sum to the total. Why?", "a": "Schemas guarantee structure, not correct values. Add a semantic check."}],
 "sources": [S["tooluse"], S["strict"], S["structured"]],
}

L["4.4"] = {
 "summary": "Validate each result. On failure, retry with the document, the bad output and the exact error. Know when a retry can't help.",
 "points": [
  "Retry with specific feedback: send the original document, the failed extraction, and the precise validation errors.",
  "Retries fix format and structure mistakes. They can't add facts the document doesn't contain.",
  "Extract a calculated_total next to the stated_total, or a conflict_detected flag, so inconsistencies surface on their own.",
  "Add a detected_pattern field to findings so you can see which code patterns cause dismissed findings.",
 ],
 "traps": [
  "Retrying again and again when the value lives in another document you didn't send.",
  "Retrying with \"try again\" and no error details.",
 ],
 "tip": "Ask: is the information in the source? If not, no retry will find it.",
 "references": G,
 "sections": [{"title": "Two kinds of error",
   "body": "Schema syntax errors (bad JSON, wrong types) are what tool use and strict schemas remove. Semantic errors (sums that don't match, values in the wrong field) still happen and need your own checks. Lab 3's starter code shows a validate-and-retry loop."}],
 "examples": [{"title": "Missing contract terms",
   "scenario": "Extraction keeps failing on payment_terms. The invoice says \"per the master agreement\", which wasn't provided. Retrying can't help; the fix is to supply that document or accept null.",
   "takeaway": "Retry for format problems, not missing information."}],
 "terms": [{"term": "Retry with error feedback", "definition": "Asking again with the specific validation errors attached."}],
 "check": [{"q": "Which retry will likely succeed: a date in the wrong format, or a date that isn't in the document?", "a": "The wrong format. A missing fact can't be fixed by retrying."}],
 "sources": [S["structured"]],
}

L["4.5"] = {
 "summary": "The Message Batches API halves the cost but can take up to 24 hours. Use it for work that can wait.",
 "points": [
  "Batches cost 50% of standard prices. Most finish within an hour, but results are only guaranteed when done or after 24 hours.",
  "Good fits: overnight reports, weekly audits, nightly test generation. Bad fits: anything someone is blocked on, such as pre-merge checks.",
  "Results come back in any order. Match them to requests by custom_id, and resend only the failures, fixed (for example, split oversized documents).",
  "Your own tools can't run in the middle of a batch request; there's no chance to return a tool result mid-request.",
 ],
 "traps": [
  "Moving a blocking pre-merge check to batches to save money.",
  "Resubmitting the whole batch when a few requests failed.",
 ],
 "tip": "Someone waiting on the answer: normal API. Answer can wait hours: batch.",
 "references": G,
 "sections": [{"title": "Planning around the 24-hour window",
   "body": "If results must be ready within 30 hours of a document arriving and a batch can take up to 24, submit at least every 6 hours; the guide's example uses 4-hour windows for safety margin. Test the prompt on a small sample first so most of the batch succeeds the first time.\n\nCurrent docs list multi-turn conversations and server tools (such as web search) as batchable. The limit the guide describes is about your own client-side tools, which need your code to run between turns."}],
 "examples": [{"title": "Nightly versus blocking",
   "scenario": "A team uses Claude for a blocking pre-merge check and a nightly tech-debt report. Moving both to batches saves money but leaves developers waiting hours to merge. The right split: synchronous for the check, batch for the report.",
   "takeaway": "Match the API to how long people can wait."}],
 "terms": [{"term": "custom_id", "definition": "Your own ID on each batch request, used to match results to requests."}],
 "check": [{"q": "Why match batch results by custom_id?", "a": "Results can come back in any order."}],
 "sources": [S["batch"]],
}

L["4.6"] = {
 "summary": "A fresh reviewer catches more than the author reviewing itself. Split big reviews into focused passes.",
 "points": [
  "In the same session, Claude keeps its earlier reasoning and is less likely to question its own choices.",
  "A second, independent instance without that context reviews more critically.",
  "Large reviews: one pass per file for local issues, then a separate pass for cross-file problems such as data flow.",
  "Ask for a confidence level on each finding, so you can route the doubtful ones to people.",
 ],
 "traps": [
  "Asking the generating session to \"review carefully\" and expecting independent results.",
  "Reviewing 20 files in one pass and getting shallow, contradictory comments.",
 ],
 "tip": "Independent instance for review; per-file passes plus an integration pass for size.",
 "references": G,
 "sections": [{"title": "Why separate passes help",
   "body": "Anthropic's \"Building effective agents\" notes that for complex tasks with several considerations, separate calls that each focus on one aspect generally perform better. The same idea drives per-file review passes followed by one pass that looks across files."}],
 "examples": [{"title": "The author missed it",
   "scenario": "Claude writes a caching layer and, in the same session, reviews it and finds nothing. A new instance given only the diff spots that cache keys ignore the user ID.",
   "takeaway": "Fresh eyes catch what the author's reasoning hides."}],
 "terms": [{"term": "Multi-pass review", "definition": "Splitting a review into focused passes, such as per-file then cross-file."}],
 "check": [{"q": "What's the main weakness of self-review in the same session?", "a": "The model still carries its earlier reasoning, so it tends to agree with itself."}],
 "sources": [S["bea"]],
}
