"""Write the cram sheet (lessons/cram.py) and trap-pattern examples into the pack. Usage: python3 lessons/apply_cram.py"""
import json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
import cram
path = os.path.join(here, "..", "packs", "isc2-ai-security-pilot.json")
pack = json.load(open(path, encoding="utf-8"))
pack["cram"] = {
    "title": "11th hour cram sheet",
    "intro": "A last look before the exam. Facts link to the sources they were checked against. Items without a source, the reminders and the trap patterns are study advice written for this app, not guidance from ISC2.",
    "sections": cram.SECTIONS,
    "reminders": cram.REMINDERS,
}
for t in pack["traps"]:
    if t["id"] in cram.EXAMPLES:
        t["example"] = cram.EXAMPLES[t["id"]]
json.dump(pack, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"Cram sheet: {len(cram.SECTIONS)} sections, {sum(len(s['items']) for s in cram.SECTIONS)} items; {len(cram.EXAMPLES)} trap examples")
