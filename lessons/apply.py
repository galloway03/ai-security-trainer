"""Merge enriched lesson content (lessons/<module>.py) into the pack. Usage: python3 lessons/apply.py d1"""
import importlib, json, os, sys
here = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, here)
mod = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "d1")
path = os.path.join(here, "..", "packs", "isc2-ai-security-pilot.json")
pack = json.load(open(path, encoding="utf-8"))
n = 0
for lesson in pack["lessons"]:
    if lesson["subdomain"] in mod.L:
        lesson.update(mod.L[lesson["subdomain"]]); n += 1
json.dump(pack, open(path, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(f"Updated {n} lessons from {mod.__name__}")
