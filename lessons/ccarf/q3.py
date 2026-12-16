"""CCAR-F Domain 3 questions (60): Claude Code Configuration & Workflows."""
from qhelp import Bank, fix
B = Bank("D3"); q = B.q

# ---- 3.1 CLAUDE.md hierarchy (10)
q("3.1", "s2", "A new developer's Claude ignores the team's testing conventions. The conventions are in the tech lead's ~/.claude/CLAUDE.md. What's the fix?",
  "Move them to the project CLAUDE.md",
  [("Ask the new developer to copy the tech lead's home folder settings onto their machine", "Works once but drifts; shared rules belong in the repo."),
   ("Add the conventions to the new developer's CLAUDE.local.md file in the project", "Local files are personal and not shared."),
   ("Put the conventions in a skill that each developer must remember to run", "Always-on standards belong in CLAUDE.md, not an on-demand skill.")],
  "User-level CLAUDE.md applies only to that user.", ["memory"], 1)
q("3.1", "s2", "Which file holds instructions shared with the whole team through version control?",
  "./CLAUDE.md or ./.claude/CLAUDE.md",
  [("~/.claude/CLAUDE.md in each developer's home folder", "User scope is personal."),
   ("CLAUDE.local.md at the project root, committed to git", "CLAUDE.local.md is meant to be gitignored."),
   ("A managed policy file that every developer edits", "Managed policy is set by IT, not edited by developers.")],
  "Project instructions are shared via source control.", ["memory"], 1)
q("3.1", "s2", "Your monorepo's CLAUDE.md is 900 lines covering every package. What's a cleaner structure?",
  "Split it into topic files in .claude/rules/ and @import what each package needs",
  [("Delete the file and rely on Claude reading the code to infer the conventions", "Conventions aren't always inferable from code."),
   ("Move everything into ~/.claude/CLAUDE.md so it loads for every project", "Personal scope isn't shared and loads everywhere."),
   ("Copy the whole file into each package folder so it's always close by", "Duplication drifts and still loads everything.")],
  "Modular files and imports keep context relevant.", ["memory"], 2)
q("3.1", "s2", "Claude behaves differently for two developers on the same repo. Which command helps check what memory files each session loaded?",
  "/memory",
  [("/compact, which shows the files loaded before summarizing", "/compact summarizes the conversation."),
   ("/rename, which lists the session's configuration sources", "/rename names the session."),
   ("/clear, which prints the loaded memory files before clearing", "/clear resets the conversation.")],
  "/memory opens and shows the memory files in use.", ["commands", "memory"], 2)
q("3.1", "s2", "Claude must never run git push --force. Where should this go?",
  "A deny permission rule in settings",
  [("A bold line in the project CLAUDE.md saying \"never force push\"", "CLAUDE.md is context, not enforced configuration."),
   ("A note in REVIEW.md telling reviewers to flag any force pushes", "Review happens after the fact."),
   ("A path-scoped rule in .claude/rules/ that matches the .git folder", "Rules are instructions, not enforcement.")],
  "Permission rules are enforced by Claude Code; a prohibition belongs there (or in a hook).", ["permissions"], 2)
q("3.1", "s2", "The team wants the formatter to run after every file Claude edits. What's the right mechanism?",
  "A PostToolUse hook on edit tools",
  [("A CLAUDE.md line asking Claude to run the formatter after each edit", "Claude may forget; it's guidance."),
   ("An allow permission rule for the formatter command", "Allowing it doesn't make it run."),
   ("A skill named /format that developers run when they remember", "Depends on someone remembering.")],
  "Actions that must run every time belong in hooks.", ["hooks", "memory"], 2)
q("3.1", "s2", "In what order does Claude Code evaluate permission rules?",
  "Deny, then ask, then allow; first match wins",
  [("Allow, then ask, then deny, so explicit allows take priority", "Deny comes first."),
   ("Most specific rule wins, whatever its type", "The docs say specificity doesn't change the order."),
   ("The rule from the most recently edited settings file wins", "Order is by rule type, not file date.")],
  "Deny rules always take precedence.", ["permissions"], 2)
q("3.1", "s2", "How do you pull a shared standards file into a package's CLAUDE.md?",
  "Add a line like @docs/standards/api.md",
  [("Add a line like #include docs/standards/api.md at the top", "C-style includes aren't supported."),
   ("Add a Markdown link and trust Claude to open the file each session", "A plain link isn't an import."),
   ("Paste the file's path into settings.json under a claudeMd key", "Imports use @path in CLAUDE.md.")],
  "@path imports expand the file into context.", ["memory"], 1)
q("3.1", "s2", "A developer wants personal notes for this project, like their sandbox URL, without committing them. Where?",
  "CLAUDE.local.md, gitignored",
  [("The project CLAUDE.md inside an HTML comment that others ignore", "Still committed and shared."),
   ("REVIEW.md, since it's only read during code reviews", "REVIEW.md is for review instructions."),
   (".mcp.json, in an extra field that Claude Code ignores", "Not an instruction file.")],
  "CLAUDE.local.md is the personal per-project file.", ["memory"], 1)
q("3.1", "s2", "A requirement says \"Prefer functional components in React.\" Which mechanism fits best?",
  "A CLAUDE.md instruction",
  [("A deny permission rule that blocks class components from being written", "Permission rules can't judge code style."),
   ("A PreToolUse hook that rejects any edit containing the word class", "Heavy-handed and error-prone for a preference."),
   ("A PostToolUse hook that rewrites class components automatically", "Overkill for a preference.")],
  "Preferences belong in CLAUDE.md; prohibitions in permissions; must-run actions in hooks.", ["memory"], 2)

# ---- 3.2 skills and commands (10)
q("3.2", "s2", "The team wants a /release-notes workflow available to everyone who clones the repo. Where should it live?",
  ".claude/skills/release-notes/SKILL.md, committed",
  [("~/.claude/skills/release-notes/SKILL.md on the lead's machine", "Personal skills aren't shared."),
   ("A section in CLAUDE.md that describes the release-notes steps", "That loads every session and isn't a command."),
   ("A file in .claude/rules/ named release-notes.md", "Rules are instructions, not invokable commands.")],
  "Project skills are shared through version control.", ["skills"], 1)
q("3.2", "s2", "A codebase-analysis skill prints thousands of lines into the main session. What frontmatter keeps that out?",
  "context: fork",
  [("argument-hint: [verbose], so users can turn output down", "Only an autocomplete hint."),
   ("disable-model-invocation: true, so Claude can't start it", "Controls who can invoke it, not where output goes."),
   ("user-invocable: false, so only Claude can run it", "Same issue; doesn't isolate output.")],
  "context: fork runs the skill in a separate subagent.", ["skills"], 1)
q("3.2", "s2", "Developers keep running /deploy without an environment name. Which frontmatter helps?",
  "argument-hint: [environment]",
  [("context: fork, which asks for missing arguments in a subagent", "Fork isolates execution; it doesn't prompt for arguments."),
   ("allowed-tools: Bash, so the skill can ask the user directly", "Tool approval doesn't hint arguments."),
   ("model: haiku, so the skill responds faster when arguments are missing", "Model choice is unrelated.")],
  "argument-hint shows expected arguments during autocomplete.", ["skills"], 1)
q("3.2", "s2", "You want a personal variant of the team's /review skill with stricter checks. What should you do?",
  "Copy it to ~/.claude/skills/ under a different name",
  [("Edit the team's skill in the repo to add your stricter checks", "That changes it for everyone."),
   ("Add your checks to the project CLAUDE.md so the skill reads them", "Affects all tasks and teammates."),
   ("Rename the team's skill so yours takes its place", "Breaks teammates' workflow.")],
  "Personal variants with different names avoid affecting teammates.", ["skills"], 1)
q("3.2", "s2", "Per current Claude Code docs, what does a skill's allowed-tools field do?",
  "Lets the listed tools run without asking while the skill is active",
  [("Blocks every tool not on the list for the rest of the session", "The docs say unlisted tools can still be called."),
   ("Installs the listed tools if they aren't already available", "It doesn't install anything."),
   ("Grants the listed tools permanently in settings.json", "The grant is temporary; use permission settings for lasting rules.")],
  "allowed-tools pre-approves; disallowed-tools blocks. The guide describes it as restricting.", ["skills"], 3)
q("3.2", "s2", "Which frontmatter field blocks tools while a skill runs, according to current docs?",
  "disallowed-tools",
  [("allowed-tools, by leaving the risky tools off the list", "Unlisted tools remain callable."),
   ("context: fork, which gives the skill no tools", "Fork isolates context; tools still follow settings."),
   ("argument-hint, set to [read-only]", "Just an autocomplete hint.")],
  "disallowed-tools blocks tools during the skill.", ["skills"], 3)
q("3.2", "s2", "A team still has .claude/commands/deploy.md. What happens with current Claude Code?",
  "It still works as /deploy; skills are the newer format",
  [("It's ignored; commands must be migrated before they'll run", "The docs say existing command files keep working."),
   ("It runs only if no CLAUDE.md exists in the project", "Unrelated."),
   ("It becomes a path-scoped rule automatically", "Commands don't turn into rules.")],
  "Custom commands were merged into skills; old command files keep working.", ["skills"], 2)
q("3.2", "s2", "Which belongs in a skill rather than CLAUDE.md?",
  "A step-by-step migration workflow run occasionally",
  [("The team's naming conventions that apply to every file", "Always-on standards go in CLAUDE.md."),
   ("The build and test commands every session needs", "Universal facts suit CLAUDE.md."),
   ("A note that the repo uses TypeScript strict mode everywhere", "Universal fact.")],
  "Skills are on-demand workflows; CLAUDE.md is always-loaded context.", ["skills", "memory"], 1)
q("3.2", "s2", "What does a context: fork skill's subagent receive as its task?",
  "The skill's content as its prompt",
  [("A full copy of your current conversation so it can continue it", "The docs say it doesn't see your conversation history."),
   ("Only the skill's name, from which it infers the task", "It gets the skill content."),
   ("Your last message and nothing else", "The skill body is the prompt.")],
  "Despite the name, context: fork starts a fresh subagent; the instructions must stand alone.", ["skills"], 3)
q("3.2", "s2", "Where do personal skills that apply to all your projects live?",
  "~/.claude/skills/<name>/SKILL.md",
  [(".claude/skills/<name>/SKILL.md inside each project you open", "That's project scope."),
   ("~/.claude/CLAUDE.md under a heading named Skills", "Instructions, not skills."),
   ("~/.claude.json under a skills key", "Not where skills are defined.")],
  "Personal skills live in the home .claude folder.", ["skills"], 1)

# ---- 3.3 path-specific rules (10)
q("3.3", "s2", "Test files sit next to components in 40 folders. Where should testing conventions go?",
  "A .claude/rules/ file with paths: [\"**/*.test.tsx\"]",
  [("A CLAUDE.md in the main tests folder, where most tests used to be", "Only covers that folder."),
   ("The root CLAUDE.md, so it's always loaded for every task", "Loads for unrelated tasks too."),
   ("A CLAUDE.md copied into each of the 40 folders", "Duplicated and hard to maintain.")],
  "Glob rules match files by type wherever they live.", ["memory"], 1)
q("3.3", "s2", "When does a rule with paths: [\"terraform/**/*\"] load?",
  "When Claude reads, writes or edits a file under terraform/",
  [("At the start of every session, whatever files are touched", "That's for rules without paths."),
   ("Only when the user types /terraform in the session", "Rules aren't commands."),
   ("Only after the session has been compacted at least once", "Unrelated to compaction.")],
  "Path-scoped rules load on matching file access.", ["memory"], 1)
q("3.3", "s2", "A rule file has no paths field. When does it load?",
  "At launch, like .claude/CLAUDE.md",
  [("Never; a paths field is required for every rule file", "Rules without paths load at launch."),
   ("Only when Claude opens a Markdown file anywhere", "No such behavior."),
   ("Only when the user runs /memory to load it", "Loads automatically.")],
  "Rules without paths load at launch with project priority.", ["memory"], 2)
q("3.3", "s2", "What's the main benefit of path-scoped rules over one big CLAUDE.md?",
  "Less irrelevant context for each task",
  [("They're enforced like permission rules and can't be ignored", "They're instructions, not enforcement."),
   ("They run as code before every edit Claude makes", "They're text, not code."),
   ("They let you skip writing a CLAUDE.md entirely, by design", "You can still have one; that's not the benefit.")],
  "Load conventions only when relevant files are touched.", ["memory"], 1)
q("3.3", "s2", "Which paths value matches .ts and .tsx files under src/?",
  "src/**/*.{ts,tsx}",
  [("src/*.ts|tsx, using a pipe to join the two extensions", "Pipes aren't glob syntax here."),
   ("src/**/*.ts+tsx, using a plus to combine extensions", "Not valid glob syntax."),
   ("regex:src/.*\\.tsx?$, using a regular expression prefix", "Rules use globs, not regex.")],
  "Brace expansion is supported.", ["memory"], 2)
q("3.3", "s2", "Conventions for one legacy folder differ from the rest of the repo and apply only there. Which fits?",
  "A CLAUDE.md in that folder",
  [("A user-level CLAUDE.md on every developer's machine", "Personal, not shared."),
   ("A deny permission rule for that folder", "Blocks access; doesn't give conventions."),
   ("An MCP resource listing the conventions for that folder", "Overcomplicated for instructions.")],
  "Folder CLAUDE.md files fit single-folder conventions; path rules fit spread-out files.", ["memory"], 2)
q("3.3", "s2", "Which frontmatter field does Claude Code read from a rule file?",
  "paths",
  [("description, which explains when the rule should apply", "The docs say paths is the only field read."),
   ("allowed-tools, which limits tools while the rule is active", "That's skill frontmatter."),
   ("context, which can fork the rule into a subagent", "That's skill frontmatter.")],
  "paths is the only rule frontmatter field; others are ignored.", ["memory"], 3)
q("3.3", "s2", "Your API conventions load even when Claude edits README.md. The rule has no frontmatter. What should you add?",
  "paths: [\"src/api/**/*\"]",
  [("A description saying the rule is for API files only", "Descriptions aren't read for rules."),
   ("A line at the top saying \"Only for API files\"", "Claude might follow it, but the rule still loads."),
   ("context: fork so it loads in a subagent instead", "Not a rule field.")],
  "Without paths, rules load at launch for every task.", ["memory"], 2)
q("3.3", "s2", "Where are paths in a project rule matched from?",
  "The folder that contains the rule's .claude folder",
  [("The user's home folder, wherever the project lives", "That's not the base for project rules."),
   ("The folder Claude was started in, even outside the project", "Project rules use the project base."),
   ("The root of the filesystem", "Patterns are relative.")],
  "The docs: project rule patterns are relative to the directory containing the .claude folder.", ["memory"], 3)
q("3.3", "s2", "Which situation best justifies a glob-pattern rule rather than a subdirectory CLAUDE.md?",
  "Migration files exist in every service's folder",
  [("One service has a unique build step that applies only there", "Folder CLAUDE.md fits."),
   ("The whole repo uses the same lint config everywhere", "Root CLAUDE.md fits."),
   ("A developer prefers tabs over spaces on their machine", "Personal preference.")],
  "Spread-out file types suit glob rules.", ["memory"], 2)

# ---- 3.4 plan mode vs direct (10)
q("3.4", "s2", "Which task most clearly calls for plan mode?",
  "Migrating a logging library used in 45+ files",
  [("Fixing a typo in one error message shown on a single page", "Small and clear."),
   ("Adding a null check to one function where the stack trace points", "Clear, single change."),
   ("Renaming a local variable inside one short private function", "Trivial.")],
  "Large, multi-file changes benefit from planning first.", ["permissions"], 1)
q("3.4", "s2", "A bug report includes a stack trace pointing to one line in one function. What's appropriate?",
  "Direct execution",
  [("Plan mode, so Claude reviews the whole architecture before touching anything", "Overkill for a clear fix."),
   ("An Explore subagent survey of every module first", "Unnecessary exploration."),
   ("A team design review meeting before any code changes", "Disproportionate.")],
  "Well-scoped fixes go straight to execution.", [], 1)
q("3.4", "s2", "What happens to your source files while Claude is in plan mode?",
  "Claude explores and proposes but doesn't edit them",
  [("Claude edits them and keeps a backup copy of each one", "Plan mode doesn't edit source."),
   ("Claude edits them only in a temporary git branch", "No edits until approval."),
   ("Claude deletes unused files to simplify the plan", "No.")],
  "Plan mode is for exploring and designing before changes.", ["permissions"], 1)
q("3.4", "s2", "You must choose between two integrations with different infrastructure needs. Why plan mode?",
  "It lays out both options before committing to one",
  [("It runs both integrations side by side and benchmarks them in production", "Plan mode doesn't deploy."),
   ("It disables tests so the comparison is faster to run", "No."),
   ("It picks the cheaper option automatically for you", "You decide after seeing the plan.")],
  "Architectural choices benefit from planning.", [], 1)
q("3.4", "s2", "A long discovery phase keeps filling the main context with file listings. What helps?",
  "Delegating discovery to the Explore subagent",
  [("Turning off CLAUDE.md so there's more room for listings", "Loses guidance; doesn't solve the problem."),
   ("Asking Claude to print listings in a smaller font", "Fonts don't affect tokens."),
   ("Switching to direct execution so it explores less carefully", "Doesn't isolate output.")],
  "Explore is a read-only subagent that returns summaries.", ["sub_agents_cc"], 2)
q("3.4", "s2", "What's a sensible way to handle a large library migration?",
  "Plan the approach in plan mode, then switch to normal mode to carry it out",
  [("Execute directly and fix problems as they appear across 45 files", "Costly rework."),
   ("Plan in plan mode and keep editing in plan mode", "Plan mode doesn't edit source."),
   ("Split it across 45 separate sessions with no shared plan", "No coherent approach.")],
  "Plan for investigation, execute for implementation.", [], 2)
q("3.4", "s2", "In plan mode, how does Claude Code research the codebase without bloating the main conversation?",
  "It delegates research to its built-in Plan subagent",
  [("It reads every file into the main context first, then summarizes", "That bloats context."),
   ("It asks the user to paste the relevant files in", "Claude can research itself."),
   ("It skips research and plans from the file names alone", "Plans need research.")],
  "The docs say plan mode delegates research to the Plan subagent.", ["sub_agents_cc"], 3)
q("3.4", "s2", "Which statement about the Explore subagent is true?",
  "It's read-only and built for searching and analyzing code",
  [("It can edit files but asks permission for each change", "It's read-only."),
   ("It's the same thing as plan mode under another name", "Plan mode is a permission mode; Explore is a subagent."),
   ("It only works when plan mode is switched on", "It can be used outside plan mode.")],
  "Explore is a fast, read-only built-in subagent.", ["sub_agents_cc"], 2)
q("3.4", "s2", "What's the difference between plan mode and the Explore subagent?",
  "Plan mode is a permission mode for your session; Explore is a read-only subagent",
  [("They're the same feature with two names in different menus", "One is a session mode, the other a subagent."),
   ("Plan mode can edit files; Explore can only read them", "Plan mode doesn't edit your source files either."),
   ("Explore only runs while plan mode is switched on", "Explore can be used outside plan mode.")],
  "Plan mode governs the main session; Explore is a built-in subagent for discovery.", ["permissions", "sub_agents_cc"], 2)
q("3.4", "s2", "Why can plan mode prevent costly rework?",
  "Design problems surface before any code changes",
  [("It writes code twice and keeps the better version", "Not how it works."),
   ("It automatically rolls back every change at the end", "It doesn't make changes."),
   ("It blocks all tool use so nothing can go wrong", "It still reads and explores.")],
  "Explore and design first, then commit to changes.", [], 1)

# ---- 3.5 iterative refinement (10)
q("3.5", "s2", "Claude keeps misreading your prose description of a date-format conversion. What's the most effective fix?",
  "Give 2-3 concrete input and output examples",
  [("Rewrite the description in longer, more formal language with definitions", "More prose rarely fixes misreading."),
   ("Ask Claude to try harder and think more carefully this time", "Doesn't add information."),
   ("Switch to a bigger model and repeat the same description", "The ambiguity remains.")],
  "Examples pin down transformations better than prose.", ["examples"], 1)
q("3.5", "s2", "What's test-driven iteration with Claude?",
  "Write tests first, then share failures to guide each round",
  [("Ask Claude to write tests after the code is merged to main", "Tests come first in this pattern."),
   ("Run tests only once, at the very end of the project", "Iteration uses failures each round."),
   ("Have Claude delete failing tests so the suite passes", "Defeats the purpose.")],
  "Failing tests give precise feedback.", [], 1)
q("3.5", "s2", "You're building a caching layer in an unfamiliar domain. What's the interview pattern?",
  "Have Claude ask you questions before it builds",
  [("Have Claude interview your users about their caching needs by email", "Not what the pattern means."),
   ("Have Claude build first and ask questions only if tests fail", "Questions come first to surface considerations."),
   ("Have Claude write a job description for a caching expert", "Unrelated.")],
  "Questions surface things like invalidation and failure modes early.", [], 1)
q("3.5", "s2", "Two bugs share a data path, and fixing one changes the other. How should you report them?",
  "In one detailed message",
  [("One at a time, waiting for each fix before mentioning the next", "Fixes interact; sequential changes can undo each other."),
   ("Only the bigger one, and hope the smaller resolves itself", "Leaves a known bug."),
   ("In two separate sessions so they don't interfere", "Separate sessions can't coordinate the fix.")],
  "Interacting issues go together; independent ones can be sequential.", [], 2)
q("3.5", "s2", "Three unrelated UI bugs are in different components. What's a reasonable approach?",
  "Fix them one at a time",
  [("Always combine every bug into one message regardless of links", "Combining is for interacting issues."),
   ("Ignore two and fix the most visible one", "Leaves bugs."),
   ("Rewrite all three components from scratch", "Disproportionate.")],
  "Independent issues can be iterated sequentially.", [], 2)
q("3.5", "s2", "A migration script mishandles null values. What feedback works best?",
  "Specific rows showing the input and the expected output",
  [("\"Handle nulls better, please\" with no further detail", "Too vague."),
   ("A link to a general article about nulls in SQL", "Not specific to your case."),
   ("The entire production database dump", "Far too much, and sensitive.")],
  "Concrete test cases fix edge cases.", [], 1)
q("3.5", "s2", "Which statement about examples matches Anthropic's prompting guidance?",
  "A few well-chosen examples reliably steer format and structure",
  [("Examples are only useful for creative writing tasks", "They help structured tasks too."),
   ("Examples confuse Claude and should be avoided in coding", "The guidance recommends them."),
   ("At least fifty examples are needed for any effect", "A few can be enough.")],
  "The docs call examples one of the most reliable steering tools.", ["examples"], 2)
q("3.5", "s2", "Before implementing, what should a good test suite for a new parser cover?",
  "Expected behavior, edge cases, and performance needs",
  [("Only the happy path, to keep the suite short and readable", "Misses edge cases."),
   ("Only performance, since correctness is obvious", "Correctness isn't obvious."),
   ("Whatever Claude happens to think of while coding", "Write the suite first.")],
  "Tests covering behavior, edges and performance guide iteration.", [], 2)
q("3.5", "s2", "Your feedback loop keeps saying \"still wrong\". What's missing?",
  "Exactly what's wrong and what's expected",
  [("A stronger tone so Claude takes it seriously", "Tone isn't information."),
   ("A request for a different programming language", "Unrelated."),
   ("More iterations with the same feedback", "Repetition without detail stalls.")],
  "Specific feedback guides progressive improvement.", [], 1)
q("3.5", "s2", "When is the interview pattern most valuable?",
  "In an unfamiliar domain with hidden design choices",
  [("For trivial one-line fixes in code you know well", "Little to surface."),
   ("When you already have a complete written spec and test suite", "Considerations are already surfaced."),
   ("Only when Claude refuses a request", "Unrelated.")],
  "Questions help most when you don't know what you don't know.", [], 2)

# ---- 3.6 CI/CD (10)
q("3.6", "s5", "A CI job running Claude Code hangs indefinitely. What's the likely fix?",
  "Run it with -p",
  [("Add --verbose so the hanging step prints more logs", "Logging doesn't stop the wait for input."),
   ("Increase the CI timeout to several hours", "It will still be waiting for input."),
   ("Add --resume so it continues the previous run", "Doesn't make it non-interactive.")],
  "-p runs Claude Code non-interactively.", ["headless"], 1)
q("3.6", "s5", "You need review findings as JSON matching a schema, to post as inline PR comments. Which flags?",
  "-p --output-format json --json-schema '<schema>'",
  [("--output-format text with a prompt saying \"reply in JSON\"", "No schema guarantee."),
   ("--verbose --output-format stream-json without a schema", "Streaming events, not schema-validated findings."),
   ("--append-system-prompt \"output JSON\" in interactive mode", "Not non-interactive or schema-checked.")],
  "The docs: --output-format json with --json-schema returns structured_output.", ["headless"], 2)
q("3.6", "s5", "A nightly CI run sometimes loops and spends far too much. Which flags cap it?",
  "--max-turns and --max-budget-usd",
  [("--verbose and --output-format json, to watch spend in logs", "Visibility isn't a cap."),
   ("--append-system-prompt \"stop early\"", "Guidance, not a limit."),
   ("--continue, so each run reuses the last session", "Doesn't cap anything.")],
  "Turn and budget limits stop runaway runs.", ["cli"], 1)
q("3.6", "s5", "You want to keep Claude Code's default system prompt and add three CI rules. Which flag?",
  "--append-system-prompt",
  [("--system-prompt, which merges your rules into the default", "--system-prompt replaces the default."),
   ("--json-schema, with the rules written as schema descriptions", "Schemas shape output, not instructions."),
   ("--settings, with the rules as a settings field", "Settings aren't prompt text.")],
  "Append extends; --system-prompt replaces.", ["cli"], 2)
q("3.6", "s5", "Where should review-only guidance, such as \"cap nits at five; skip generated files\", go?",
  "REVIEW.md at the repo root",
  [("CLAUDE.md, so every task in the repo follows the nit cap", "CLAUDE.md is for project-wide context, not review-only rules."),
   ("A comment at the top of every pull request description", "Not durable or consistent."),
   ("The CI job's environment variables", "Not where instructions belong.")],
  "REVIEW.md holds instructions for reviews alone.", ["review"], 2)
q("3.6", "s5", "Why use a separate Claude instance to review code that Claude generated in CI?",
  "The generating session keeps its reasoning and is less likely to question it",
  [("Separate instances always use a more capable model", "Model choice is separate."),
   ("The same session can't read diffs", "It can; independence is the point."),
   ("CI pipelines forbid reusing sessions", "No such rule.")],
  "Independent review instances catch more.", [], 2)
q("3.6", "s5", "A review re-runs after new commits and reposts old comments. What fixes this?",
  "Include the earlier findings and ask only for new or unresolved issues",
  [("Delete all previous comments before every run", "Loses history and discussion."),
   ("Lower the model temperature so it repeats less", "Doesn't stop duplicates."),
   ("Run the review only on the first commit of each PR", "Misses later changes.")],
  "Prior findings in context prevent duplicate comments.", [], 2)
q("3.6", "s5", "Generated tests keep duplicating existing ones. What helps most?",
  "Provide the existing test files in context",
  [("Ask Claude to generate twice as many tests", "More duplicates."),
   ("Delete the old tests first", "Loses coverage."),
   ("Run test generation with --max-turns 1", "Fewer turns doesn't avoid duplicates.")],
  "Seeing current tests avoids repeating them.", [], 1)
q("3.6", "s5", "Where should testing standards and available fixtures be documented for CI-run Claude Code?",
  "In CLAUDE.md",
  [("In REVIEW.md, since CI is a kind of review", "REVIEW.md is for review instructions only."),
   ("In the CI YAML file as comments", "Claude doesn't read comments there as instructions."),
   ("In a personal ~/.claude/CLAUDE.md on the CI runner", "Fragile and not shared.")],
  "CLAUDE.md provides project context, including in CI.", ["memory"], 2)
q("3.6", "s5", "Does the local /code-review command follow the repo's REVIEW.md?",
  "Yes, the root REVIEW.md, in Claude Code v2.1.333 or later",
  [("No, only the hosted Code Review service ever reads it", "Docs say the local command follows the root REVIEW.md in recent versions."),
   ("Only if it's imported from CLAUDE.md with @REVIEW.md", "No import needed."),
   ("Only when --json-schema is set on the command", "Unrelated.")],
  "Recent docs: local /code-review follows the root REVIEW.md (v2.1.333+).", ["review"], 3)

F = lambda i, o, n: fix(B, i, o, n)
from qhelp import fixwhy
W = lambda i, o, n: fixwhy(B, i, o, n)
W("c3.2-007", "Unrelated.", "Whether CLAUDE.md exists has no effect on command files.")
W("c3.4-001", "Trivial.", "A one-line rename is trivial and needs no plan.")
W("c3.4-003", "No.", "Plan mode doesn't delete files to simplify anything.")
W("c3.4-004", "No.", "Plan mode doesn't touch tests at all.")
W("c3.4-006", "Costly rework.", "Design problems found halfway through 45 files mean costly rework.")
W("c3.5-003", "Unrelated.", "Writing a job description has nothing to do with the pattern.")
W("c3.5-005", "Leaves bugs.", "Ignoring two bugs leaves them in the product.")
W("c3.5-006", "Too vague.", "Too vague to tell Claude what correct output looks like.")
W("c3.5-009", "Unrelated.", "Switching languages doesn't address the missing detail.")
W("c3.5-010", "Unrelated.", "Refusals have nothing to do with the interview pattern.")
W("c3.6-006", "No such rule.", "No CI rule forbids reusing sessions; independence is the reason.")
W("c3.6-010", "Unrelated.", "--json-schema shapes output; it doesn't affect REVIEW.md.")
F("c3.1-001", "Move them to the project CLAUDE.md", "Move the conventions into the project CLAUDE.md so they're committed with the repo")
F("c3.1-005", "A deny permission rule in settings", "A deny permission rule in the project's settings, which Claude Code enforces")
F("c3.1-006", "A PostToolUse hook on edit tools", "A PostToolUse hook that runs the formatter after Write and Edit calls")
F("c3.1-008", "Add a line like @docs/standards/api.md", "Add an import line such as @docs/standards/api.md to that package's CLAUDE.md")
F("c3.1-010", "A CLAUDE.md instruction", "An instruction in the project CLAUDE.md, since it's a preference rather than a ban")
F("c3.2-009", "The skill's content as its prompt", "The skill's content becomes its prompt; it doesn't see your conversation")
F("c3.3-003", "At launch, like .claude/CLAUDE.md", "At launch, with the same priority as .claude/CLAUDE.md")
F("c3.3-004", "Less irrelevant context for each task", "Each task loads only the conventions for the files it touches, so less irrelevant context")
F("c3.3-006", "A CLAUDE.md in that folder", "A CLAUDE.md placed inside that legacy folder, which loads when Claude works there")
F("c3.3-010", "Migration files exist in every service's folder", "Migration files exist in every service's folder and share the same conventions")
F("c3.4-004", "It lays out both options before committing to one", "It lets Claude research and lay out both options, with trade-offs, before any code is written")
F("c3.4-005", "Delegating discovery to the Explore subagent", "Delegating discovery to the built-in Explore subagent, which returns a summary")
F("c3.5-001", "Give 2-3 concrete input and output examples", "Give 2-3 concrete examples of an input and the exact output you expect")
F("c3.5-003", "Have Claude ask you questions before it builds", "Have Claude question you about requirements and risks before it starts building")
F("c3.5-004", "In one detailed message", "In one detailed message that explains how the two bugs interact")
F("c3.6-001", "Run it with -p", "Run Claude Code with -p so it runs without waiting for input")
F("c3.6-005", "REVIEW.md at the repo root", "REVIEW.md at the repository root, which holds instructions for reviews only")
F("c3.6-009", "In CLAUDE.md", "In the project CLAUDE.md, which CI-run Claude Code reads as project context")
F("c3.5-002", "Ask Claude to write tests after the code is merged to main", "Ask Claude to write the tests only after the code is merged to main")
F("c3.6-008", "Ask Claude to generate twice as many tests", "Ask Claude to generate twice as many tests and keep the best")
F("c3.3-002", "At the start of every session, whatever files are touched", "At the start of every session, whatever files end up being touched")
F("c3.5-004", "One at a time, waiting for each fix before mentioning the next", "One at a time, waiting for each fix to land before mentioning the next bug")
F("c3.1-006", "A CLAUDE.md line asking Claude to run the formatter after each edit", "A CLAUDE.md line asking Claude to remember to run the formatter after each edit")
F("c3.3-003", "Never; a paths field is required for every rule file", "Never; a paths field is required in every rule file's frontmatter")
F("c3.1-003", "Delete the file and rely on Claude reading the code to infer the conventions", "Delete the file and rely on Claude reading the code to infer each package's conventions")
F("c3.5-006", "\"Handle nulls better, please\" with no further detail", "\"Handle nulls better, please\" with no further detail or examples")
F("c3.4-008", "It can edit files but asks permission for each change", "It can edit files but asks your permission before each change")
F("c3.6-010", "No, only the hosted Code Review service ever reads it", "No, only the hosted Code Review service on GitHub ever reads it")
F("c3.2-005", "Blocks every tool not on the list for the rest of the session", "Blocks every tool that isn't on the list for the rest of the session")
