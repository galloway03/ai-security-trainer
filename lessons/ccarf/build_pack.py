"""Assemble the CCAR-F v1.2 draft pack from its parts. Usage: python3 lessons/ccarf/build_pack.py

Writes packs/ccar-f-v1.2.json. The pack stays under "drafts" in packs/manifest.json until it has
questions and Mimi has reviewed it. Anthropic content only: nothing from the ISC2 pack.
"""
import importlib, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import pack_base, labs

LESSON_MODULES = ["d1"]                      # d2..d5 arrive in later pull requests

lessons, refs = [], {pack_base.GUIDE["id"]: pack_base.GUIDE}
for name in LESSON_MODULES:
    mod = importlib.import_module(name)
    for sid, body in mod.L.items():
        lessons.append(dict(subdomain=sid, **body))

pack = {
 "schemaVersion": 1, "id": "ccar-f-v1.2", "name": "Claude Certified Architect – Foundations (CCAR-F) v1.2",
 "shortName": "CCAR-F", "version": "2026.12-draft", "examOwner": "Anthropic",
 "description": "Study pack for Anthropic's Claude Certified Architect – Foundations exam, built on exam guide v1.2.",
 "exam": pack_base.EXAM, "domains": pack_base.DOMAINS, "scenarios": pack_base.SCENARIOS,
 "references": list(refs.values()),
 "referenceNote": "Lessons follow the task statements in the exam guide v1.2 and link to the Anthropic docs used to check them. "
                  "Where the guide and current docs differ, the lesson says so.",
 "reviewNote": "Draft. Lessons and labs were checked against Anthropic's docs in December 2026. Questions are not written yet.",
 "lessons": lessons, "labs": labs.LABS, "flashcards": [], "traps": [], "questions": [],
}
out = os.path.join(HERE, "..", "..", "packs", "ccar-f-v1.2.json")
with open(out, "w", encoding="utf-8", newline="\n") as f:
    json.dump(pack, f, indent=1, ensure_ascii=False); f.write("\n")
print(f"Wrote {os.path.relpath(out)}: {len(lessons)} lessons, {len(pack['labs'])} labs, {len(pack['questions'])} questions")
