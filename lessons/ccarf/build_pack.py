"""Assemble the CCAR-F v1.2 draft pack from its parts. Usage: python3 lessons/ccarf/build_pack.py

Writes packs/ccar-f-v1.2.json. The pack is listed under "published" in packs/manifest.json. Anthropic content only: nothing from the ISC2 pack.
"""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pack_base, labs, extras, cases

LESSON_MODULES = ["d1", "d2", "d3", "d4", "d5"]
QUESTION_MODULES = ["q1", "q2", "q3", "q4", "q5"]

lessons, refs = [], {pack_base.GUIDE["id"]: pack_base.GUIDE}
questions = []
for name in QUESTION_MODULES:
    questions += importlib.import_module(name).B.items
# What changed in v1.2. Each item is in the v1.2 guide text; that it is new comes from a video
# walkthrough (transcript shared by Mimi), because the v1.1 guide itself wasn't available to compare.
VIDEO = {"title": "Manifold AI Learning (Nachiketh Murthy), YouTube walkthrough of Claude Architect guide v1.2 changes, Dec 2026",
         "url": "https://youtu.be/Sj-gkbIDhio"}
NEW_NOTE = ("These items are in the v1.2 exam guide. A video walkthrough of the December update names them as new; "
            "the v1.1 guide itself wasn't available to compare.")
NEW_V12 = {
 "3.1": ["Permission rules in settings files and hooks count as enforced configuration.",
         "Choosing between a CLAUDE.md instruction, a permission rule and a hook: preference, prohibition, or an action that must run every time."],
 "3.6": ["--max-turns and --max-budget-usd to cap a non-interactive run's turns and spend.",
         "--system-prompt (replace the default) versus --append-system-prompt (add to it).",
         "REVIEW.md as repository instructions used only for code review."],
 "5.1": ["Sliding windows over long conversation history and retrieved results.",
         "Tool definitions also take up context."],
}
for name in LESSON_MODULES:
    mod = importlib.import_module(name)
    for sid, body in mod.L.items():
        body = dict(body)
        if sid in NEW_V12:
            body["sections"] = [{"title": "New in v1.2", "body": NEW_NOTE, "bullets": NEW_V12[sid]}] + body.get("sections", [])
            body["sources"] = body.get("sources", []) + [VIDEO]
        for k, v in cases.extras(sid).items():          # real-world cases and code
            body[k] = body.get(k, []) + v
        seen = {x["url"] for x in body.get("sources", [])}
        for c in body["cases"]:
            if c["url"] not in seen:
                body["sources"] = body.get("sources", []) + [{"title": c["source"], "url": c["url"]}]
                seen.add(c["url"])
        lessons.append(dict(subdomain=sid, **body))

# "Where to find it": domain and task statement from the guide's own outline, with its PDF page.
GUIDE_PAGE = {"1.1": 5, "1.2": 5, "1.3": 6, "1.4": 7, "1.5": 7, "1.6": 8, "1.7": 8, "2.1": 9, "2.2": 9, "2.3": 10,
              "2.4": 11, "2.5": 11, "3.1": 12, "3.2": 13, "3.3": 13, "3.4": 14, "3.5": 15, "3.6": 15, "4.1": 16,
              "4.2": 17, "4.3": 17, "4.4": 18, "4.5": 19, "4.6": 20, "5.1": 20, "5.2": 21, "5.3": 22, "5.4": 22,
              "5.5": 23, "5.6": 24}
SUB = {s["id"]: (d, s) for d in pack_base.DOMAINS for s in d["subdomains"]}
def guide_loc(sid):
    d, s = SUB[sid]
    return {"id": pack_base.GUIDE["id"], "chapter": f"Domain {d['id'][1:]}: {d['name']}",
            "section": f"Task Statement {sid}: {s['name']}", "pages": str(GUIDE_PAGE[sid])}
for item in questions + lessons:
    item["references"] = [guide_loc(item["subdomain"])]

pack = {
 "schemaVersion": 1, "id": "ccar-f-v1.2", "name": "Claude Certified Architect – Foundations (CCAR-F) v1.2",
 "shortName": "CCAR-F", "version": "2026.12", "examOwner": "Anthropic",
 "description": "Study pack for Anthropic's Claude Certified Architect – Foundations exam, built on exam guide v1.2.",
 "exam": dict(pack_base.EXAM, kind="skills"), "questionStyle": "scenario", "domains": pack_base.DOMAINS, "scenarios": pack_base.SCENARIOS,
 "references": list(refs.values()),
 "referenceNote": "Lessons follow the task statements in the exam guide v1.2 and link to the Anthropic docs used to check them. "
                  "Where the guide and current docs differ, the lesson says so.",
 "reviewNote": "Questions, lessons, labs, flashcards and trap patterns were fact-checked against the exam guide v1.2 and Anthropic's docs on 2026-12-16.",
 "lessons": lessons, "labs": labs.LABS, "flashcards": extras.FLASHCARDS, "traps": extras.TRAPS, "questions": questions,
 "cram": {"title": "11th hour cram sheet", "intro": extras.CRAM_INTRO, "sections": [{"title": "New in v1.2", "items": [
   {"term": "3.1 Enforcement choice", "text": "CLAUDE.md for preferences, permission rules for prohibitions, hooks for must-run actions. Permission rules and hooks are enforced configuration.", "sources": [VIDEO]},
   {"term": "3.6 CI flags", "text": "--max-turns, --max-budget-usd, --system-prompt (replace), --append-system-prompt (add), and REVIEW.md for review-only rules.", "sources": [VIDEO]},
   {"term": "5.1 Context", "text": "Sliding windows over history and retrieved results; tool definitions use context too.", "sources": [VIDEO]}]}] + extras.CRAM_SECTIONS, "reminders": extras.CRAM_REMINDERS},
}
out = os.path.join(HERE, "..", "..", "packs", "ccar-f-v1.2.json")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(pack, f, indent=1, ensure_ascii=False); f.write("\n")
print(f"Wrote {os.path.relpath(out)}: {len(lessons)} lessons, {len(pack['labs'])} labs, {len(pack['questions'])} questions")
