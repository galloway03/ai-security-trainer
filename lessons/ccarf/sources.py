"""Sources used by the CCAR-F lessons, questions, traps and cram sheet. Each was opened in December 2026."""

def s(title, url):
    return {"title": title, "url": url}

S = {
 "loop": s("Claude Agent SDK docs: How the agent loop works", "https://code.claude.com/docs/en/agent-sdk/agent-loop.md"),
 "subagents": s("Claude Agent SDK docs: Subagents in the SDK", "https://code.claude.com/docs/en/agent-sdk/subagents"),
 "hooks": s("Claude Agent SDK docs: Intercept and control agent behavior with hooks", "https://code.claude.com/docs/en/agent-sdk/hooks"),
 "sessions": s("Claude Agent SDK docs: Work with sessions", "https://code.claude.com/docs/en/agent-sdk/sessions"),
 "cli_sessions": s("Claude Code docs: Sessions (name, resume, branch)", "https://code.claude.com/docs/en/sessions.md"),
 "tooluse": s("Claude API docs: How to implement tool use", "https://platform.claude.com/docs/en/agents-and-tools/tool-use/implement-tool-use"),
 "strict": s("Claude API docs: Strict tool use", "https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use"),
 "structured": s("Claude API docs: Structured outputs", "https://platform.claude.com/docs/en/build-with-claude/structured-outputs"),
 "batch": s("Claude API docs: Batch processing", "https://platform.claude.com/docs/en/build-with-claude/batch-processing"),
 "examples": s("Claude API docs: Prompting best practices (use examples effectively)", "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/multishot-prompting"),
 "longctx": s("Claude API docs: Prompting best practices (long context prompting)", "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/long-context-tips"),
 "mcp_tools": s("Model Context Protocol specification: Tools (error handling)", "https://modelcontextprotocol.io/specification/2025-06-18/server/tools.md"),
 "cc_mcp": s("Claude Code docs: Connect Claude Code to tools via MCP", "https://code.claude.com/docs/en/mcp"),
 "tools_ref": s("Claude Code docs: Tools reference", "https://code.claude.com/docs/en/tools-reference.md"),
 "memory": s("Claude Code docs: How Claude remembers your project", "https://code.claude.com/docs/en/memory.md"),
 "skills": s("Claude Code docs: Skills", "https://code.claude.com/docs/en/skills.md"),
 "permissions": s("Claude Code docs: Configure permissions", "https://code.claude.com/docs/en/permissions.md"),
 "sub_agents_cc": s("Claude Code docs: Subagents (built-in Explore and Plan)", "https://code.claude.com/docs/en/sub-agents.md"),
 "commands": s("Claude Code docs: Commands reference", "https://code.claude.com/docs/en/commands"),
 "headless": s("Claude Code docs: Run Claude Code programmatically (-p)", "https://code.claude.com/docs/en/headless.md"),
 "cli": s("Claude Code docs: CLI reference", "https://code.claude.com/docs/en/cli-reference"),
 "review": s("Claude Code docs: Customize Code Review (REVIEW.md)", "https://code.claude.com/docs/en/code-review-customize.md"),
 "bea": s("Anthropic Engineering: Building effective agents", "https://www.anthropic.com/research/building-effective-agents"),
 "research": s("Anthropic Engineering: How we built our multi-agent research system", "https://www.anthropic.com/engineering/multi-agent-research-system"),
 "lost": s("Liu et al., Lost in the Middle: How Language Models Use Long Contexts (TACL 2024)", "https://arxiv.org/abs/2307.03172"),
}
GUIDE_REF = "ccarf-guide-v1.2"
