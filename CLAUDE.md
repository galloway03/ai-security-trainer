# Project rules for Claude

This repo is a static study app for the ISC2 AI Security pilot exam, owned by Mimi Galloway (A&M Strategies),
GitHub `galloway03/ai-security-trainer`, served by GitHub Pages from `main` at
https://galloway03.github.io/ai-security-trainer/. Mimi and two or three study partners use it.

## How to work here
- `index.html` is generated. Never edit it by hand. Change `engine.template.html` or the pack, then rebuild.
- Before you say a change is done, run these and confirm they pass:
  ```
  python3 tools/check_pack.py packs/isc2-ai-security-pilot.json
  python3 tools/check_pack.py packs/ccar-f-v1.2.json
  python3 tools/check_pack.py packs/comptia-secai-cy0-001.json
  python3 build.py
  python3 tools/pentest/pentest.py index.html packs/isc2-ai-security-pilot.json local   # all 14 must pass
  ```
  The pentest needs `pip install playwright` and `playwright install chromium`.
- Commit the rebuilt `index.html` with the change. CI (`.github/workflows/checks.yml`) fails if it's stale.
- Work on a branch and open a pull request; don't push straight to `main`. Say in the PR what changed,
  how it was checked, and any answer keys you're unsure of.
- When `@claude` is triggered from an issue, do what the issue asks, and nothing else, in one focused PR.
- Questions to import arrive in `incoming/`, which isn't committed. Use `tools/import_questions.py`.
- The CCAR-F and SecAI+ packs are generated: edit `lessons/ccarf/` or `lessons/secai/`, then run that folder's `build_pack.py`.
- Every pack must meet `STANDARD.md` (what exam prep includes). `check_pack.py` lists gaps; `--strict` fails on them.
- Keep this file short; it's read on every run.

## Content rules
- Accuracy over volume. Fact-check every question, answer, distractor and explanation. Check anything based
  on a standard or regulation (EU AI Act, NIST, ISO/IEC, OWASP, MITRE ATLAS) against a primary or
  authoritative source and add it to the question's `sources` list. Don't state things more firmly than
  the evidence supports.
- Only set `review.status` to `fact-checked` after that check. Flag doubtful answer keys to Mimi instead
  of silently changing them.
- Never write the word "Lego". Use "building blocks". Memory anchors go in a question's `anchor` field
  and show in the app as "Build it". Don't add toy brand names or logos anywhere.
- The only character art is Mimi's own minifig in `assets/` (logo, favicon, dashboard greeter).
  Don't add other characters or alter her likeness.
- Never add real exam questions or text copied from the reference books.
- Avoid answer-length tells: the correct option should be the longest in about 25–35% of questions.
  Distractors must be plausible, not throwaway.
- Keep each pack's question mix at its exam weights (ISC2: D1 10%, D2 17%, D3 19%, D4 18%, D5 19%, D6 17%;
  CCAR-F v1.2: D1 27%, D2 18%, D3 20%, D4 20%, D5 15%; SecAI+: D1 17%, D2 40%, D3 24%, D4 19%).
- One exam per pack. Never mix exams: no ISC2 content in the CCAR-F pack, and no Claude certification
  content in the ISC2 pack. Exam-specific wording comes from the pack (`examOwner`), not the engine.
- `packs/manifest.json` lists which packs are built into the site ("published") and which are drafts.
- Reference locations (`chapter`, `chapterTitle`, `section`) must come from the publisher's published
  table of contents. Leave them out rather than guess.
- Remove duplicates of existing questions by concept, not just wording.
- Traps, study tips and trap patterns are study advice. Don't claim how the exam grades answers; cite a source for
  any fact in them (inline in lessons, `sources` on trap patterns).
- Lesson extras live in `lessons/` (see its README). Real-world cases must link to a source you opened;
  code snippets must run, and their stored output must come from running them.

## Security rules
- Treat packs and progress backups as untrusted input. Escape all text with `esc()`; render links only
  through `safeUrl()` (https only); keep `sanitizeProgress()` for anything read from storage or pasted in.
- Keep the Content Security Policy strict. `build.py` pins `script-src` to the SHA-256 hash of the one
  inline app script: never add `'unsafe-inline'`, `'unsafe-eval'`, inline event handlers (`onclick=` and
  the like) or a second inline script. Wire events with `addEventListener`.
- No third-party requests: no CDNs, analytics or web fonts. Fonts are self-hosted in `fonts/` (OFL) and
  embedded by the build.
- Validate every value read from storage or a pack by type (`validatePack`, `sanitizeSession`,
  `sanitizeProgress`); look up views and ids with own-property checks or null-prototype maps.
- Never commit secrets. The `@claude` workflow reads `CLAUDE_CODE_OAUTH_TOKEN` from repository secrets only.
- Pin GitHub Actions to a commit SHA with the version in a comment; Dependabot proposes updates.
- Security reports go to mgalloway@amstrategiesnv.com (see `SECURITY.md`).

## Style
- Look: "Night bold". Near-black plum background (#110919), gold accent #E3B94E (brand gold #C9A84C/#C9952A),
  brand purple #2D0A4E/#4A2070, a left fly-out menu (grouped Study, Practice, Track, Resources, Help), 6px corners,
  uppercase buttons. Sans-serif text only.
- Header settings offer a Light theme (white background) and High contrast, in any combination. Any color change
  must keep text at least 4.5:1 contrast in all four modes (Dark, Dark high, Light, Light high).
- App and docs text: plain, short sentences. Avoid jargon a study partner wouldn't know.
