"""CCAR-F Domain 3 lessons: Claude Code Configuration & Workflows (20%). Checked against the docs in sources.py."""
from sources import S, GUIDE_REF
G = [GUIDE_REF]
L = {}

L["3.1"] = {
 "summary": "CLAUDE.md files give Claude instructions at user, project and folder level. They guide; settings permissions and hooks enforce.",
 "points": [
  "User: ~/.claude/CLAUDE.md, only you. Project: ./CLAUDE.md or ./.claude/CLAUDE.md, shared through the repo. Local: CLAUDE.local.md, yours, kept out of git.",
  "CLAUDE.md files in subfolders load when Claude works on files there. All found files are combined, not overriding each other.",
  "@path imports another file, so each package can pull in only the standards it needs. Big files can be split into .claude/rules/.",
  "/memory shows and edits the memory files, which helps when behavior differs between people or sessions.",
 ],
 "traps": [
  "Putting team rules in ~/.claude/CLAUDE.md. New teammates never get them.",
  "Using CLAUDE.md for a hard ban. Claude treats it as context; use a permission deny rule or a hook.",
 ],
 "tip": "Preference: CLAUDE.md. Prohibition: a permission rule. Must run every time: a hook.",
 "references": G,
 "sections": [{"title": "Guidance versus enforcement",
   "body": "The docs say Claude treats CLAUDE.md as context, not enforced configuration. Permission rules in settings files are enforced by Claude Code, not the model, and are checked in the order deny, then ask, then allow; the first match wins. Hooks run your own code at fixed points, so they suit actions that must happen every time, such as running a formatter after each edit."}],
 "examples": [{"title": "The new hire who missed the rules",
   "scenario": "A senior developer's testing conventions live in their ~/.claude/CLAUDE.md. A new team member's Claude never follows them. Moving the rules to the project CLAUDE.md fixes it for everyone.",
   "takeaway": "Shared rules belong in project-level files."}],
 "terms": [{"term": "@import", "definition": "A line like @docs/testing.md in CLAUDE.md that loads another file's contents."},
           {"term": "Permission rule", "definition": "An allow, ask or deny entry in settings that Claude Code enforces."}],
 "check": [{"q": "Claude must never run rm -rf. Where does that go?", "a": "A deny permission rule (or a PreToolUse hook), not CLAUDE.md."}],
 "sources": [S["memory"], S["permissions"]],
}

L["3.2"] = {
 "summary": "Skills package a reusable workflow in SKILL.md and load only when used. Custom commands have been merged into skills.",
 "points": [
  "Project skills live in .claude/skills/<name>/SKILL.md and are shared through the repo; personal ones in ~/.claude/skills/. Old .claude/commands/ files still work.",
  "context: fork runs the skill in a fresh subagent, so long or exploratory output stays out of your main conversation.",
  "argument-hint shows what arguments to type, for example [issue-number].",
  "Use a skill for task-specific, on-demand workflows. Use CLAUDE.md for standards that should always apply.",
 ],
 "traps": [
  "Editing a team skill to suit yourself. Make a personal copy with a different name in ~/.claude/skills/.",
  "Thinking allowed-tools blocks other tools. In current docs it pre-approves the listed tools; disallowed-tools blocks.",
 ],
 "tip": "The guide describes allowed-tools as restricting tools during a skill. For the exam, expect that wording; in practice, block with disallowed-tools.",
 "references": G,
 "sections": [{"title": "allowed-tools: guide versus current docs",
   "body": "The guide says allowed-tools limits what a skill can do. The current skills docs say allowed-tools lets Claude use the listed tools without asking, that Claude can still call unlisted tools under your permission settings, and that disallowed-tools is how you block tools while a skill runs.\n\ncontext: fork doesn't copy your conversation: it starts a new subagent whose prompt is the skill content, so the skill's instructions must stand on their own."}],
 "examples": [{"title": "A noisy analysis skill",
   "scenario": "A codebase-audit skill prints hundreds of lines and crowds out the main session. Adding context: fork runs it in its own subagent; only the summary comes back.",
   "takeaway": "Fork skills whose output is long or exploratory."}],
 "terms": [{"term": "SKILL.md", "definition": "The file that defines a skill: YAML frontmatter plus instructions."},
           {"term": "context: fork", "definition": "Frontmatter that runs the skill in a separate subagent."}],
 "check": [{"q": "Where does a team-wide /review command go?", "a": "In the project: .claude/skills/review/SKILL.md (or the older .claude/commands/review.md), committed to the repo."}],
 "sources": [S["skills"]],
}

L["3.3"] = {
 "summary": "Rules in .claude/rules/ with a paths list load only when Claude works on matching files. That keeps context small.",
 "points": [
  "Add YAML frontmatter with paths, for example paths: [\"terraform/**/*\"]. Rules with no paths load at startup.",
  "Glob rules suit conventions that follow file type, not folder, such as **/*.test.tsx for tests spread across the codebase.",
  "A folder CLAUDE.md only covers that folder. A path rule can cover matching files anywhere.",
  "A path rule loads when Claude reads, writes or edits a matching file.",
 ],
 "traps": [
  "Putting test conventions in one folder's CLAUDE.md when test files live everywhere.",
  "Putting every convention in the root CLAUDE.md, so all of it loads for every task.",
 ],
 "tip": "Same kind of file in many folders: path rule. One folder's special rules: that folder's CLAUDE.md.",
 "references": G,
 "sections": [{"title": "How patterns match",
   "body": "Patterns are relative to the project. The docs show **/*.ts for .ts files anywhere and src/**/* for everything under src/. Brace expansion such as src/**/*.{ts,tsx} is supported. paths is the only frontmatter field a rule uses."}],
 "examples": [{"title": "Tests everywhere",
   "scenario": "Test files sit next to their components in 40 folders. A rule with paths: [\"**/*.test.tsx\"] applies the testing conventions to every one of them, and stays out of context when Claude edits other files.",
   "takeaway": "Match by pattern when files are spread out."}],
 "terms": [{"term": "Path-scoped rule", "definition": "A .claude/rules/ file with a paths field, loaded only for matching files."}],
 "check": [{"q": "Why prefer a path rule over a root CLAUDE.md section for Terraform conventions?", "a": "It loads only when Terraform files are touched, saving context for everything else."}],
 "sources": [S["memory"]],
}

L["3.4"] = {
 "summary": "Plan first for big, uncertain or architectural changes. Go straight to the edit for small, clear ones.",
 "points": [
  "Plan mode suits multi-file changes, migrations, and choices between several valid designs.",
  "Direct execution suits clear, small fixes, such as one function with a known bug and a stack trace.",
  "In plan mode Claude explores and proposes without editing your source until you approve.",
  "The built-in Explore subagent does read-only searching in its own context and returns a summary, saving your main context.",
 ],
 "traps": [
  "Planning a one-line validation fix. It adds time without reducing risk.",
  "Starting a 45-file migration with direct edits and discovering a design problem halfway.",
 ],
 "tip": "Several valid approaches or many files: plan. One obvious fix: just do it.",
 "references": G,
 "sections": [{"title": "Plan, then execute",
   "body": "A common pattern is to plan the change (investigate, compare options, agree an approach) and then switch to normal mode to carry it out. In plan mode, Claude Code hands codebase research to its built-in Plan subagent so the exploration stays in a separate context."}],
 "examples": [{"title": "Two integration options",
   "scenario": "A team must pick between a message queue and webhooks for a new integration. Each needs different infrastructure. Plan mode lets Claude lay out both, with trade-offs, before any code is written.",
   "takeaway": "Architectural choices deserve a plan."}],
 "terms": [{"term": "Plan mode", "definition": "A permission mode where Claude explores and plans but doesn't edit source files."},
           {"term": "Explore subagent", "definition": "A built-in, read-only subagent for searching and analyzing a codebase."}],
 "check": [{"q": "Add a date check to one function with a clear bug report: plan mode or direct?", "a": "Direct execution."}],
 "sources": [S["permissions"], S["sub_agents_cc"]],
}

L["3.5"] = {
 "summary": "Iterate with concrete feedback: examples, tests, and questions. Vague feedback gets vague fixes.",
 "points": [
  "When a description keeps being misread, give 2 or 3 input and output examples.",
  "Write tests first, then share the failures so each round targets a real gap.",
  "Interview pattern: ask Claude to question you first, to surface things like cache invalidation or failure modes.",
  "Fix interacting problems together in one detailed message; fix independent ones one at a time.",
 ],
 "traps": [
  "Repeating \"handle edge cases better\" instead of giving the failing input and the expected output.",
  "Sending fixes one by one when they affect each other, so each fix breaks the last.",
 ],
 "tip": "Show, don't describe: an example or a failing test beats another paragraph of instructions.",
 "references": G,
 "sections": [{"title": "Why examples work",
   "body": "Anthropic's prompting guidance calls examples one of the most reliable ways to steer format, tone and structure. In a coding session, a small table of inputs and expected outputs pins down a transformation better than prose."}],
 "examples": [{"title": "Nulls in a migration",
   "scenario": "A migration script crashes on null values. Instead of \"handle nulls\", the developer gives three rows (a null, an empty string, a valid value) and the exact expected output for each. The next version handles all three.",
   "takeaway": "Specific test cases fix edge cases."}],
 "terms": [{"term": "Interview pattern", "definition": "Asking Claude to question you about requirements before it builds."}],
 "check": [{"q": "Two bugs share the same data path. Fix them in one message or two?", "a": "One detailed message, because the fixes interact."}],
 "sources": [S["examples"]],
}

L["3.6"] = {
 "summary": "In CI, run Claude Code with -p, get JSON back, cap turns and spend, and keep review rules in the repo.",
 "points": [
  "-p (--print) runs without an interactive prompt, so the job can't hang waiting for input.",
  "--output-format json gives machine-readable output; add --json-schema to get a structured_output field that matches your schema.",
  "--max-turns and --max-budget-usd stop a run that would loop or overspend. --system-prompt replaces the default system prompt; --append-system-prompt adds to it.",
  "CLAUDE.md gives project context (test standards, fixtures, review criteria). REVIEW.md holds review-only instructions: what to flag, at what severity, what to skip.",
 ],
 "traps": [
  "Letting the session that wrote the code also review it. A fresh, independent instance catches more.",
  "Re-running a review without the earlier findings, so the same comments get posted again.",
 ],
 "tip": "Replace the whole system prompt: --system-prompt. Add a few rules to it: --append-system-prompt.",
 "references": G,
 "sections": [{"title": "Review instructions",
   "body": "Claude Code's Code Review reads CLAUDE.md as project context and REVIEW.md as review-only instructions. The docs' example REVIEW.md caps nits, skips generated files, and lists checks to always run. The local /code-review command also follows the root REVIEW.md in Claude Code v2.1.333 or later.\n\nWhen re-reviewing after new commits, include the previous findings and ask for only new or still-open issues. For test generation, include the existing tests so Claude doesn't repeat covered cases."}],
 "examples": [{"title": "A CI job that hung",
   "scenario": "A pipeline step runs claude \"review this PR\" and never finishes: it's waiting at an interactive prompt. Adding -p, --output-format json and --max-turns makes it finish and return parseable results.",
   "takeaway": "Non-interactive mode and limits are essential in CI."}],
 "terms": [{"term": "-p / --print", "definition": "Runs Claude Code non-interactively and prints the result."},
           {"term": "REVIEW.md", "definition": "A repository file with instructions used only for code review."}],
 "check": [{"q": "You want findings as JSON to post as inline PR comments. Which flags?", "a": "-p with --output-format json and --json-schema."}],
 "sources": [S["headless"], S["cli"], S["review"]],
}
