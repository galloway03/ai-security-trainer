"""CCAR-F Domain 4 questions (60): Prompt Engineering & Structured Output."""
from qhelp import Bank, fix
B = Bank("D4"); q = B.q

# ---- 4.1 explicit criteria (10)
q("4.1", "s5", "An automated reviewer flags many correct comments as \"inaccurate\". The prompt says \"check that comments are accurate.\" What's the best rewrite?",
  "Flag a comment only when its claim contradicts what the code does",
  [("Check comments very carefully and be conservative about flagging them", "\"Be conservative\" doesn't define what counts as wrong."),
   ("Only report comment issues you're at least 90 percent confident about", "Confidence filtering doesn't fix vague criteria."),
   ("Check every comment for grammar, spelling and accuracy together", "Broadens the scope and adds more noise.")],
  "Specific criteria beat general caution.", ["examples"], 1)
q("4.1", "s5", "Developers ignore the CI reviewer because most of its style findings are wrong, though its security findings are good. What's the best short-term move?",
  "Turn off the style category while you fix its prompt",
  [("Keep every category on and ask developers to read each finding", "Noise keeps eroding trust in the good findings."),
   ("Turn off the security findings too so the output stays consistent", "Removes the category that's working."),
   ("Add \"be more careful with style\" to the existing prompt", "Too vague to improve precision.")],
  "Disabling a high false-positive category restores trust while you improve it.", [], 2)
q("4.1", "s5", "Why doesn't \"only report high-confidence findings\" reliably cut false positives?",
  "It doesn't say which issues count",
  [("Claude can't estimate its confidence in any situation", "Overstated; the real gap is missing criteria."),
   ("The API ignores instructions that mention confidence", "There's no such API behavior."),
   ("Confidence instructions always raise the number of findings", "Not a documented effect.")],
  "Categorical criteria improve precision; confidence filters don't define the target.", [], 2)
q("4.1", "s5", "Which review instruction is most explicit?",
  "Report SQL built from user input by string concatenation; skip naming and formatting",
  [("Report anything that seems risky or could cause problems later", "Doesn't say what counts as risky."),
   ("Be thorough but don't overwhelm developers with too many comments", "Gives a tone, not criteria."),
   ("Focus on whatever matters most to the team this quarter", "Leaves the target undefined.")],
  "Name what to report and what to skip.", [], 1)
q("4.1", "s5", "Severity ratings for the same kind of issue vary from PR to PR. What helps most?",
  "Define each severity level with a concrete code example",
  [("Ask Claude to think harder before assigning each severity", "Thinking more doesn't define the levels."),
   ("Use a single severity level so ratings can never disagree", "Throws away useful information."),
   ("Have developers re-rate every finding by hand afterward", "Moves the work instead of fixing consistency.")],
  "Concrete examples per level give consistent classification.", ["examples"], 1)
q("4.1", "s5", "What effect do frequent false positives have on a review tool?",
  "Developers stop trusting even its accurate findings",
  [("They raise recall, because more real issues get caught along the way", "Noise doesn't improve recall."),
   ("They have no effect as long as the true findings are correct", "Distrust spreads across categories."),
   ("They mainly raise API costs and have little other effect", "Lost trust is the main harm.")],
  "High false-positive categories undermine confidence in accurate ones.", [], 1)
q("4.1", "s5", "A team intentionally uses a pattern the reviewer keeps flagging. What should the prompt do?",
  "List that pattern as something to skip",
  [("Tell the reviewer to be less strict about everything", "Too vague, and may hide real issues."),
   ("Ask developers to remove the pattern throughout the codebase", "Changes the code to suit the tool."),
   ("Raise the minimum confidence required for every finding", "Doesn't target the pattern.")],
  "Explicit skip lists for known local patterns cut noise.", [], 1)
q("4.1", "s6", "An extraction prompt says \"extract the important fields.\" Results vary widely. What's the fix?",
  "Name each field to extract and define it",
  [("Add \"be accurate and thorough\" at the start of the prompt", "Doesn't say which fields matter."),
   ("Switch to a larger model and keep the same instruction", "The ambiguity stays in the prompt."),
   ("Run the extraction three times and keep the longest result", "Longest isn't the same as correct.")],
  "Explicit criteria make output consistent.", [], 1)
q("4.1", "s5", "Which is a categorical criterion rather than a confidence filter?",
  "Report API routes that lack authorization checks",
  [("Report only the findings you're completely sure about", "That's a confidence filter."),
   ("Report findings scored above 0.8 confidence", "Also a confidence filter."),
   ("Report fewer findings than in the previous review", "A count target, not a category.")],
  "Categories define what to report.", [], 2)
q("4.1", "s5", "After turning off a noisy category, what should happen before turning it back on?",
  "Rewrite its criteria with examples and test them",
  [("Wait a month so developers forget the earlier noise", "Time doesn't fix the prompt."),
   ("Turn it back on with a warning label for developers", "The noise continues."),
   ("Re-enable it only for senior developers' pull requests", "Doesn't improve precision.")],
  "Improve the prompt, then re-enable.", [], 2)

# ---- 4.2 few-shot (10)
q("4.2", "s5", "Detailed instructions still produce review comments in inconsistent formats. What's the most effective fix?",
  "Add a few examples showing the exact format",
  [("Repeat the format instructions three times in the prompt", "Repetition rarely fixes format drift."),
   ("Write the format instructions in capital letters", "Emphasis doesn't show what the format looks like."),
   ("Clean up every comment afterward with regular expressions", "Fragile, and treats the symptom.")],
  "Examples are among the most reliable ways to steer format.", ["examples"], 1)
q("4.2", "s1", "The support agent picks the wrong tool for borderline requests. How should few-shot examples be built?",
  "Show 2-4 borderline requests, the tool chosen, and why the others were wrong",
  [("Show 20 easy requests where the right tool is obvious", "Easy cases don't teach the ambiguity."),
   ("Show one example per tool with no explanation of the choice", "Doesn't show reasoning on hard cases."),
   ("Show examples from an unrelated product to avoid bias", "Irrelevant examples don't help.")],
  "Target the ambiguous cases and show the reasoning.", ["examples"], 2)
q("4.2", "s5", "Why can good few-shot examples help with cases you didn't list?",
  "They teach the judgment behind the choices",
  [("They add the listed cases to a lookup table the model checks", "No lookup table is involved."),
   ("They retrain the model's weights for the rest of the session", "Prompts don't change weights."),
   ("They make the model match inputs by exact string comparison", "Examples aren't matching rules.")],
  "Examples help the model generalize to new patterns.", ["examples"], 2)
q("4.2", "s6", "Extraction returns empty citations for papers that use a bibliography instead of inline citations. What's the fix?",
  "Add examples of extraction from both citation styles",
  [("Mark the citations field optional so empty results are allowed", "Hides the problem instead of fixing it."),
   ("Tell Claude that citations are very important to the team", "Doesn't show how to find them."),
   ("Strip the bibliographies out of the papers before extraction", "Removes the information you need.")],
  "Examples covering varied structures reduce empty extractions.", ["examples"], 1)
q("4.2", "s5", "How many examples does the guide suggest for ambiguous scenarios?",
  "Two to four, targeted at the ambiguity",
  [("At least twenty, so every possible case is covered", "Not what the guide suggests."),
   ("Exactly one, to avoid confusing the model", "Too few to show a contrast."),
   ("None; instructions alone work better for judgment calls", "Examples help judgment.")],
  "A small, targeted set is recommended.", [], 1)
q("4.2", "s5", "False positives come from code that looks risky but is fine. Which examples help most?",
  "Pairs showing acceptable code next to a real problem",
  [("Only examples of real problems, the more the better", "Doesn't teach what to skip."),
   ("Only examples of acceptable code from this repo", "Doesn't teach what to flag."),
   ("Mixed examples with no explanation of the difference", "The contrast needs explaining.")],
  "Contrasting examples reduce false positives while still generalizing.", [], 2)
q("4.2", "s6", "Recipes give measurements like \"about two cups\" or \"500 g\", and values are sometimes invented. What helps?",
  "Examples showing how to record informal measurements",
  [("A required numeric field for every single measurement", "Required fields push the model to invent values."),
   ("A line in the prompt saying \"never hallucinate values\"", "Too vague to change behavior reliably."),
   ("Removing informal measurements from the input first", "Throws away real data.")],
  "Few-shot examples reduce hallucination in extraction.", [], 2)
q("4.2", "s5", "What should each example in a review prompt show to get consistent output?",
  "Location, issue, severity and suggested fix",
  [("Only the line number where the issue occurs", "Too little to act on."),
   ("A paragraph of free-form discussion about the code", "No consistent shape to copy."),
   ("The reviewer's confidence score and nothing else", "Not actionable.")],
  "Examples demonstrating the full format make output consistent.", [], 1)
q("4.2", "s5", "Where do few-shot examples add the most value?",
  "On ambiguous cases where instructions keep failing",
  [("On cases the model already handles perfectly", "Little left to gain there."),
   ("Only on creative writing, not on technical tasks", "They help technical tasks too."),
   ("Only when the model has no tools available", "Unrelated to tool availability.")],
  "Use examples where instructions alone are inconsistent.", ["examples"], 1)
q("4.2", "s6", "Methodology details sometimes sit in a methods section and sometimes in the body text. Extraction misses the second kind. What helps?",
  "An example that extracts methodology from body text",
  [("Requiring every paper to include a methods section", "You don't control the source documents."),
   ("Extracting only from methods sections from now on", "Misses the data in body text."),
   ("Raising max_tokens for the extraction request", "Output length isn't the problem.")],
  "Show examples of each document structure you expect.", [], 2)

# ---- 4.3 structured output (10)
q("4.3", "s6", "What's the most reliable way to get schema-compliant structured data from Claude?",
  "Tool use with a JSON schema",
  [("A prompt asking for valid JSON, with one example", "Prompting alone can still produce malformed JSON."),
   ("Asking for YAML and converting it to JSON afterward", "Adds another parsing step that can fail."),
   ("Pulling JSON out of free text with regular expressions", "Fragile.")],
  "Tool use with schemas (and strict tools) guarantees structure.", ["strict", "structured"], 1)
q("4.3", "s6", "Strict tool use is on, yet line items still don't add up to the total. Why?",
  "Schemas check structure, not whether values are right",
  [("Strict mode only validates the first field in the schema", "It validates the whole schema."),
   ("The schema must list the total twice to enforce the sum", "Schemas can't express arithmetic rules."),
   ("Strict mode doesn't apply to numeric fields", "Numbers are type-checked like everything else.")],
  "Semantic errors need your own validation.", ["strict"], 2)
q("4.3", "s6", "Some invoices have no PO number, but po_number is required. Claude invents numbers. What's the fix?",
  "Make po_number nullable",
  [("Keep it required and add \"don't invent values\" to the prompt", "Requiring a value still pushes Claude to fill it."),
   ("Remove po_number from the schema entirely", "Loses it on invoices that have one."),
   ("Give po_number a default value of \"PO-0000\"", "Inserts false data.")],
  "Nullable fields prevent fabricated values.", [], 1)
q("4.3", "s6", "Document categories keep growing, and new ones get forced into the wrong enum value. What's a good schema pattern?",
  "Add an \"other\" value plus a detail string",
  [("Remove the enum and accept any free-text category", "Loses consistency for known categories."),
   ("Add every category you can think of right now", "You can't foresee them all."),
   ("Reject any document that doesn't fit the current list", "Loses data.")],
  "\"other\" plus a detail field keeps categories extensible.", [], 1)
q("4.3", "s6", "Per the guide, several extraction schemas exist and the document type is unknown. Which tool_choice guarantees one is called?",
  "\"any\"",
  [("\"auto\", since Claude will usually pick one", "auto allows a plain text reply."),
   ("\"none\", with the schemas pasted into the prompt", "none blocks tool use."),
   ("\"tool\", naming the most common schema", "Forces one schema whatever the document type.")],
  "\"any\" requires some tool call; some current models reject it.", ["tooluse"], 2)
q("4.3", "s6", "Where do you read the extracted data when using an extraction tool?",
  "In the tool_use block's input",
  [("In the text block that follows the tool call", "The structured data is in the tool input."),
   ("In the stop_reason field of the response", "That's just a reason code."),
   ("In the tool_result you send back to Claude", "You send results; the data arrived in tool_use.")],
  "The model's structured output is the tool input.", ["tooluse"], 1)
q("4.3", "s6", "Some fields are genuinely ambiguous in the source. Which enum design helps?",
  "Include an \"unclear\" value",
  [("Force a best guess from the existing values", "Hides real ambiguity."),
   ("Drop ambiguous documents from the pipeline", "Loses data."),
   ("Replace the enum with a yes/no boolean", "Loses detail.")],
  "\"unclear\" lets the model report ambiguity honestly.", [], 1)
q("4.3", "s6", "Sources format dates as \"3/4/26\", \"4 March 2026\" and \"2026-03-04\". What should go with a strict date field?",
  "Normalization rules in the prompt saying which format to output",
  [("Nothing extra, because the schema converts formats itself", "Schemas validate; they don't convert."),
   ("A regular expression the model must apply in its reasoning", "Not how schemas or prompts are best used."),
   ("Three separate date fields, one for each source format", "Pushes the problem downstream.")],
  "Pair strict schemas with normalization instructions.", [], 2)
q("4.3", "s6", "Which statement about strict tool use is accurate?",
  "It constrains tool inputs to match your JSON schema",
  [("It guarantees that extracted values are factually correct", "It checks structure, not truth."),
   ("It makes Claude call a tool on every turn", "That's tool_choice, not strict mode."),
   ("It removes the need to write a schema at all", "It requires a schema.")],
  "The docs describe grammar-constrained sampling to schema-valid inputs.", ["strict"], 2)
q("4.3", "s6", "What's the difference between structured outputs (JSON outputs) and strict tool use?",
  "JSON outputs shape Claude's reply; strict tool use validates tool inputs",
  [("They're two names for the same feature in different SDKs", "The docs describe them as separate, complementary features."),
   ("JSON outputs guarantee correct values; strict tools only check types", "Neither guarantees correct values."),
   ("Strict tool use only works when tool_choice forces a tool", "Strict tools work with auto too; the docs suggest that pairing.")],
  "The docs: JSON outputs control the response format; strict tool use validates tool names and inputs. They can be combined.", ["structured", "strict"], 2)

# ---- 4.4 validation and retry (10)
q("4.4", "s6", "A validation check fails. What should the retry request include?",
  "The document, the failed output, and the exact errors",
  [("Only the words \"try again, more carefully\"", "Gives nothing specific to fix."),
   ("Only the document, exactly as in the first attempt", "Same input is likely to give the same output."),
   ("Only the validation error message", "Without the source, there's nothing to correct from.")],
  "Retry with error feedback guides self-correction.", [], 1)
q("4.4", "s6", "Which failure will a retry most likely fix?",
  "A date returned in the wrong format",
  [("A tax ID that doesn't appear anywhere in the document", "Missing information can't be retried into existence."),
   ("Terms defined in an external contract that wasn't provided", "The data is in another document."),
   ("A field the source document simply doesn't contain", "The information is absent.")],
  "Format and structure errors are retryable; absent facts are not.", [], 1)
q("4.4", "s6", "Extraction keeps failing on payment_terms because the invoice says \"per the master agreement\". What's right?",
  "Stop retrying; supply that agreement or accept null",
  [("Retry five more times with stronger wording", "The data still isn't there."),
   ("Let the model infer the usual payment terms", "That's fabrication."),
   ("Mark the field required so the model must fill it", "Forces an invented value.")],
  "Retries can't recover information that's absent.", [], 2)
q("4.4", "s6", "How can an extraction pipeline catch its own arithmetic mistakes?",
  "Extract calculated_total next to stated_total and compare",
  [("Ask the model to double-check its sums before answering", "Self-checking in the same call is unreliable."),
   ("Use a wider number type for the totals in the schema", "Types don't check sums."),
   ("Round every value to whole numbers before saving", "Hides discrepancies instead of catching them.")],
  "Self-correction fields surface inconsistencies.", [], 2)
q("4.4", "s6", "Two parts of a source document disagree on the delivery date. What schema field helps?",
  "A conflict_detected boolean",
  [("Keep only the later of the two dates", "Hides the conflict."),
   ("Average the two dates into one", "Invents a date."),
   ("Drop the delivery date field from the schema", "Loses the data.")],
  "Flag inconsistent source data explicitly.", [], 1)
q("4.4", "s5", "Developers dismiss many review findings. How can you see which code patterns cause them?",
  "Add a detected_pattern field to each finding",
  [("Ask developers to write longer notes when they dismiss findings", "Free-text notes are hard to analyze."),
   ("Delete dismissed findings from the logs to reduce noise", "Throws away the data you need."),
   ("Lower the model's temperature for reviews", "Doesn't help you analyze dismissals.")],
  "Structured pattern tags enable systematic false-positive analysis.", [], 2)
q("4.4", "s6", "Which kind of error do tool use and strict schemas remove?",
  "JSON syntax and type errors",
  [("Values placed in the wrong field", "That's a semantic error; still possible."),
   ("Totals that don't match the line items", "Also semantic."),
   ("Facts missing from the source document", "Not a schema problem.")],
  "Schemas fix syntax; meaning needs validation.", ["strict"], 2)
q("4.4", "s6", "A retry loop runs until success, up to 20 times. What's wrong with this design?",
  "It wastes calls when retrying can't fix the error",
  [("Twenty is too few attempts for real documents", "The count isn't the problem."),
   ("Retries should never include the error details", "They should include them."),
   ("Nothing; more retries always improve results", "Not when the data is absent.")],
  "Track which errors are retryable and stop on those that aren't.", [], 2)
q("4.4", "s6", "What's the difference between semantic and syntax errors in extraction?",
  "Syntax is broken structure; semantic is wrong meaning",
  [("They're the same thing under two different names", "They're different kinds of error."),
   ("Syntax errors are worse because they can't be detected", "Syntax errors are easy to detect."),
   ("Strict schemas always catch semantic errors too", "Schemas don't check meaning.")],
  "Wrong sums or fields are semantic; invalid JSON is syntax.", [], 1)
q("4.4", "s6", "Your retry adds the error \"total must equal sum of line_items (32.50 vs 42.50)\". Why is this better than \"invalid\"?",
  "It tells the model exactly what to correct",
  [("Longer prompts always produce better answers", "Length isn't what helps."),
   ("The API requires numbers in retry messages", "There's no such rule."),
   ("It makes the retry request cost less", "Cost isn't the point.")],
  "Specific errors guide correction.", [], 1)

# ---- 4.5 batch (10)
q("4.5", "s5", "A team moves its blocking pre-merge check to the Message Batches API to save money. What's the problem?",
  "Batches can take up to 24 hours, so developers wait",
  [("Batch requests can't include a system prompt", "They can."),
   ("Batches cost more than normal calls for small requests", "They cost 50% less."),
   ("Batch results can't be returned as JSON", "They can.")],
  "Batches suit work that can wait, not blocking checks.", ["batch"], 1)
q("4.5", "s6", "Batch results come back in a different order than submitted. How do you match them?",
  "By custom_id",
  [("By position in the results list", "Order isn't guaranteed."),
   ("By the timestamp on each result", "Timestamps don't identify requests."),
   ("By comparing each output's text to the inputs", "Fragile and slow.")],
  "The docs: always use custom_id.", ["batch"], 1)
q("4.5", "s6", "What discount does the Message Batches API give?",
  "50% of standard prices",
  [("10% off standard prices", "That's not the documented figure."),
   ("90% off, but only for the smallest models", "Not what the docs say."),
   ("No discount; batches are only about throughput", "There is a discount.")],
  "The docs: usage is charged at 50 percent of standard prices.", ["batch"], 1)
q("4.5", "s6", "Five of 100 documents in a batch fail because they're too long. What's the best handling?",
  "Resubmit only those five, split into smaller chunks",
  [("Resubmit all 100 documents unchanged", "Wastes cost and repeats the failures."),
   ("Resubmit the five documents unchanged", "They'll fail again for the same reason."),
   ("Drop the five documents from the results", "Loses data you need.")],
  "Resend only failures, changed so they can succeed.", ["batch"], 1)
q("4.5", "s6", "Results must be ready within 30 hours of a document arriving, and a batch may take 24 hours. How often should you submit?",
  "At least every 6 hours (the guide's example uses 4 for margin)",
  [("Once a day, at midnight", "A document arriving just after midnight could wait up to 48 hours."),
   ("Once every 24 hours, to match the batch window", "Same problem: waiting time plus 24 hours exceeds 30."),
   ("Only once 100 documents have queued up", "Could wait indefinitely.")],
  "Waiting time plus up to 24 hours of processing must stay within 30.", ["batch"], 3)
q("4.5", "s6", "Before batching 50,000 documents, what reduces costly resubmissions?",
  "Refine the prompt on a small sample first",
  [("Submit all 50,000 and fix failures afterward", "Expensive if the prompt is flawed."),
   ("Use the largest model for the whole batch", "Doesn't fix a flawed prompt."),
   ("Split the work into 50,000 one-document batches", "Adds overhead without improving quality.")],
  "Maximize first-pass success before scaling up.", [], 2)
q("4.5", "s6", "Which workload fits the Message Batches API?",
  "A weekly audit of contract extractions",
  [("A live chat with customers", "Needs immediate replies."),
   ("A pre-merge check developers wait on", "Blocking work."),
   ("Autocomplete suggestions in a code editor", "Needs instant responses.")],
  "Latency-tolerant, non-blocking work suits batches.", ["batch"], 1)
q("4.5", "s6", "Why can't your own client-side tools run in the middle of a batch request?",
  "Your code has no chance to return a tool result mid-request",
  [("Batch requests don't accept tool definitions at all", "Current docs list tool use as batchable."),
   ("Tools are always billed at full price in batches", "Not the reason."),
   ("Batch prompts are limited to a single sentence", "No such rule.")],
  "Your code can't run between turns inside a batch request; server tools work, per current docs.", ["batch"], 3)
q("4.5", "s6", "Which result types can a batch request end with?",
  "succeeded, errored, canceled or expired",
  [("succeeded or failed, nothing else", "There are four result types."),
   ("pending, running or done", "Those aren't result types."),
   ("ok, retry or skip", "Not the documented types.")],
  "Errored, canceled and expired requests aren't billed.", ["batch"], 2)
q("4.5", "s6", "Does the Message Batches API guarantee results within one hour?",
  "No; most batches finish within an hour, but it can take up to 24",
  [("Yes; batches always complete within sixty minutes", "The docs give no such guarantee."),
   ("Yes, if the batch has fewer than 1,000 requests", "Size doesn't create a latency guarantee."),
   ("No; batches always take exactly 24 hours", "Most finish much sooner.")],
  "The docs: results are available when done or after 24 hours; most complete within an hour.", ["batch"], 2)

# ---- 4.6 multi-instance and multi-pass review (10)
q("4.6", "s5", "Claude generated a feature, then reviewed it in the same session and found nothing. A teammate found a bug. What's the better design?",
  "Review with a separate instance that lacks the generator's reasoning",
  [("Ask the same session to review it again, more carefully", "Still biased by its own reasoning."),
   ("Turn on extended thinking in the same session", "Same context, same blind spots."),
   ("Skip the review step and rely on the tests alone", "Tests may not cover the bug.")],
  "Independent instances catch more than self-review.", [], 1)
q("4.6", "s5", "Why is self-review in the same session weak?",
  "The model keeps the reasoning behind its choices",
  [("The model can't read code that it wrote itself", "It can read it fine."),
   ("Sessions expire before a review can finish", "That isn't the issue."),
   ("Review only works with a different model family", "Independence matters, not model family.")],
  "Retained context makes it less likely to question itself.", [], 1)
q("4.6", "s5", "A 20-file PR review gives contradictory findings. What's the better architecture?",
  "Per-file passes, then a cross-file integration pass",
  [("One pass with a longer, more detailed prompt", "Attention still spreads too thin."),
   ("Review only the first ten files of the PR", "Leaves files unreviewed."),
   ("Two identical full passes, keeping what both agree on", "Same weakness twice.")],
  "Split local and cross-file analysis.", ["bea"], 1)
q("4.6", "s5", "What should the integration pass in a multi-pass review focus on?",
  "Data flow and interactions across files",
  [("Typos and spelling inside each file", "Local; per-file passes handle it."),
   ("Formatting within individual functions", "Local."),
   ("The quality of comments in each file", "Local.")],
  "Integration passes find cross-file issues.", [], 1)
q("4.6", "s5", "How can a verification pass help route findings to people?",
  "Have the model report confidence for each finding",
  [("Have the model leave out findings it's unsure about", "Throws away information."),
   ("Send every finding to a person regardless", "Ignores limited reviewer time."),
   ("Sort findings alphabetically by file name", "Not a routing signal.")],
  "Per-finding confidence enables calibrated routing.", [], 2)
q("4.6", "s5", "A review pass tags each finding with a confidence level. A third are low confidence. What's a sensible routing?",
  "Post high-confidence findings; send low-confidence ones to a person first",
  [("Post every finding automatically, whatever its confidence", "Low-confidence findings add noise and erode trust."),
   ("Drop all low-confidence findings without anyone seeing them", "Some may be real issues."),
   ("Ask the same pass to re-rate them until they're all high", "Re-rating in the same context isn't independent verification.")],
  "Per-finding confidence lets you route review attention where it's needed.", [], 2)
q("4.6", "s5", "Per-file passes find local bugs well but miss a broken API contract between two files. What's missing?",
  "A cross-file integration pass",
  [("A bigger model for the per-file passes", "Still can't see across files."),
   ("More per-file passes over the same files", "Same blind spot."),
   ("Shorter prompts for each per-file pass", "Unrelated to the gap.")],
  "Integration passes catch what per-file passes can't see.", [], 1)
q("4.6", "s5", "Anthropic's \"Building effective agents\" says tasks with several considerations generally go better when:",
  "Each consideration gets its own focused call",
  [("Everything is handled in one large call", "The post says the opposite."),
   ("The model is told to respond more quickly", "Not something the post claims."),
   ("Tool access is removed from the model", "Not the point made.")],
  "Focused calls give each aspect full attention.", ["bea"], 2)
q("4.6", "s5", "What should the independent reviewer receive?",
  "The code or diff, without the generator's reasoning",
  [("The generator's full conversation, for context", "Brings the same bias along."),
   ("Only the names of the files that changed", "Too little to review."),
   ("Only the test results from the CI run", "Can't review code it can't see.")],
  "Independence means fresh context.", [], 2)
q("4.6", "s5", "The per-file pass says a function is safe; the integration pass says its caller passes unchecked input. What's likely?",
  "Both can be right; the risk only shows across files",
  [("The per-file pass must be wrong", "Locally the function may be fine."),
   ("The integration pass must be hallucinating", "Cross-file issues are its job."),
   ("Run a third pass and take the majority view", "A vote doesn't replace analysis.")],
  "Integration passes reveal issues invisible in isolation.", [], 3)

F = lambda i, o, n: fix(B, i, o, n)
from qhelp import fixwhy
W = lambda i, o, n: fixwhy(B, i, o, n)
W("c4.3-001", "Fragile.", "Regex extraction breaks on small format changes.")
W("c4.3-004", "Loses data.", "Rejecting documents throws away their data.")
W("c4.3-007", "Loses data.", "Dropping documents throws away their data.")
W("c4.3-007", "Loses detail.", "A boolean can't carry the categories you need.")
W("c4.4-007", "Also semantic.", "Mismatched totals are also a semantic error.")
W("c4.5-001", "They can.", "Batch requests can include a system prompt.")
W("c4.5-001", "They can.", "Batch results can be JSON like any other response.")
W("c4.5-007", "Blocking work.", "Developers are blocked waiting on it.")
W("c4.5-008", "No such rule.", "There's no rule limiting batch prompts to one sentence.")
W("c4.6-004", "Local.", "Formatting within a function is a local issue.")
W("c4.6-004", "Local.", "Comment quality in one file is a local issue.")
F("c4.1-003", "It doesn't say which issues count", "It never defines which issues count, so Claude still guesses what to flag")
F("c4.1-007", "List that pattern as something to skip", "List that pattern explicitly as an accepted local pattern to skip")
F("c4.1-008", "Name each field to extract and define it", "Name each field to extract and define exactly what belongs in it")
F("c4.2-003", "They teach the judgment behind the choices", "They show the reasoning behind each choice, which Claude can apply to new cases")
F("c4.3-003", "Make po_number nullable", "Make po_number nullable so Claude can return null when it's missing")
F("c4.3-006", "In the tool_use block's input", "In the input field of the tool_use block Claude returns")
F("c4.3-007", "Include an \"unclear\" value", "Include an \"unclear\" value for cases the source doesn't settle")
F("c4.4-005", "A conflict_detected boolean", "A conflict_detected boolean set when the source contradicts itself")
F("c4.5-002", "By custom_id", "By the custom_id you set on each request")
F("c4.6-007", "A cross-file integration pass", "A separate integration pass that looks at how the files interact")
F("c4.2-006", "Mixed examples with no explanation of the difference", "Mixed examples with no explanation of the difference between them")
F("c4.2-010", "Requiring every paper to include a methods section", "Requiring every paper to include a separate methods section")
F("c4.6-002", "Review only works with a different model family", "Review only works when a different model family does it")
F("c4.6-004", "Formatting within individual functions", "Formatting and indentation within individual functions")
F("c4.2-009", "Only on creative writing, not on technical tasks", "Only on creative writing tasks, not on technical ones like review")
F("c4.4-003", "Mark the field required so the model must fill it", "Mark the field required so the model is forced to fill it in")
F("c4.4-004", "Ask the model to double-check its sums before answering", "Ask the model to double-check all of its sums before answering")
F("c4.4-001", "Only the document, exactly as in the first attempt", "Only the document, sent exactly as in the first attempt")
F("c4.4-008", "Retries should never include the error details", "Retries should never include the validation error details")
F("c4.6-008", "The model is told to respond more quickly", "The model is told to respond more quickly and briefly")
F("c4.1-007", "Ask developers to remove the pattern throughout the codebase", "Ask developers to remove the pattern everywhere throughout the codebase")
F("c4.3-008", "A regular expression the model must apply in its reasoning", "A regular expression the model must apply while it reasons about dates")
F("c4.6-009", "The generator's full conversation, for context", "The generator's full conversation, so it has all the context")
