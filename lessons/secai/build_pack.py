"""Assemble the CompTIA SecAI+ (CY0-001) pack from its parts. Usage: python3 lessons/secai/build_pack.py

Writes packs/comptia-secai-cy0-001.json. CompTIA SecAI+ content only: nothing from the ISC2 or CCAR-F packs.
"""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pack_base, labs, extras

LESSON_MODULES = ["d1", "d2", "d3", "d4"]
QUESTION_MODULES = ["q1", "q2a", "q2b", "q3", "q4"]

questions = []
for name in QUESTION_MODULES:
    questions += importlib.import_module(name).B.items
lessons = []
for name in LESSON_MODULES:
    for sid, body in importlib.import_module(name).L.items():
        lessons.append(dict(subdomain=sid, **body))

pack = {
 "schemaVersion": 1, "id": "comptia-secai-cy0-001", "name": "CompTIA SecAI+ (CY0-001)",
 "shortName": "SecAI+", "version": "2026.12", "examOwner": "CompTIA",
 "description": "Study pack for CompTIA's SecAI+ exam (CY0-001, V1), built on the exam objectives.",
 "exam": pack_base.EXAM, "domains": pack_base.DOMAINS,
 "references": [pack_base.OBJ, pack_base.BOOK],
 "referenceNote": "Lessons and questions follow the 15 objectives in CompTIA's exam objectives document. "
                  "Book chapters come from the published contents of the Sybex study guide; no book text is used.",
 "reviewNote": "Questions, lessons, labs, flashcards and trap patterns were checked against the sources listed with each item on 2026-12-29.",
 "lessons": lessons, "labs": labs.LABS, "flashcards": extras.FLASHCARDS, "traps": extras.TRAPS, "questions": questions,
 "cram": {"title": "11th hour cram sheet", "intro": extras.CRAM_INTRO, "sections": extras.CRAM_SECTIONS,
          "reminders": extras.CRAM_REMINDERS},
}
out = os.path.join(HERE, "..", "..", "packs", "comptia-secai-cy0-001.json")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(pack, f, indent=1, ensure_ascii=False); f.write("\n")
print(f"Wrote {os.path.relpath(out)}: {len(lessons)} lessons, {len(pack['labs'])} labs, "
      f"{len(pack['flashcards'])} flashcards, {len(questions)} questions")
