"""Check a pack before publishing. Exits non-zero on errors.

Usage: python3 tools/check_pack.py packs/isc2-ai-security-pilot.json [--strict]
Gaps against STANDARD.md are listed; --strict makes them errors.
"""
import json, re, sys, collections
from urllib.parse import urlparse

args = [a for a in sys.argv[1:] if not a.startswith("--")]
strict = "--strict" in sys.argv
path = args[0] if args else "packs/isc2-ai-security-pilot.json"
p = json.load(open(path, encoding="utf-8"))
errors, warnings = [], []
subs = {s["id"] for d in p["domains"] for s in d["subdomains"]}
doms = {d["id"] for d in p["domains"]}
refs = {r["id"] for r in p.get("references", [])}

if sum(d["weight"] for d in p["domains"]) != 100:
    errors.append("Domain weights don't add up to 100.")

missing_ww = []
seen_ids, seen_stems = set(), {}
for q in p["questions"]:
    qid = q.get("id", "?")
    if qid in seen_ids: errors.append(f"{qid}: duplicate id")
    seen_ids.add(qid)
    if q.get("domain") not in doms: errors.append(f"{qid}: unknown domain {q.get('domain')}")
    if q.get("subdomain") not in subs: errors.append(f"{qid}: unknown subdomain {q.get('subdomain')}")
    opts = q.get("options", [])
    if len(opts) < 2 or len(set(opts)) != len(opts): errors.append(f"{qid}: options missing or repeated")
    kind = q.get("kind", "single")
    ans = q.get("answer")
    if kind not in ("single", "multi", "order", "match"): errors.append(f"{qid}: unknown kind {kind}")
    elif kind == "single" and not (isinstance(ans, int) and 0 <= ans < len(opts)): errors.append(f"{qid}: answer index out of range")
    elif kind == "multi" and not (isinstance(ans, list) and 2 <= len(ans) < len(opts) and len(set(ans)) == len(ans) and all(isinstance(i, int) and 0 <= i < len(opts) for i in ans)): errors.append(f"{qid}: multi answer must list 2+ distinct option indexes")
    elif kind == "order" and len(opts) < 3: errors.append(f"{qid}: order question needs 3+ steps")
    elif kind == "match":
        t = q.get("targets") or []
        if not (2 <= len(t) <= 8 and isinstance(ans, list) and len(ans) == len(opts) and all(isinstance(i, int) and 0 <= i < len(t) for i in ans)): errors.append(f"{qid}: match needs targets and one target index per option")
    if len(opts) > 8: errors.append(f"{qid}: at most 8 options")
    right = set(ans) if kind == "multi" and isinstance(ans, list) else ({ans} if isinstance(ans, int) else set())
    ww = q.get("whyWrong")
    if kind in ("order", "match"):
        if not q.get("explanation"): errors.append(f"{qid}: needs an explanation")
    elif ww is None:
        missing_ww.append(qid)
    elif not (isinstance(ww, list) and len(ww) == len(opts)):
        errors.append(f"{qid}: whyWrong needs one entry per option")
    else:
        for i, w in enumerate(ww):
            if i in right and w: errors.append(f"{qid}: whyWrong has text for a correct answer")
            if i not in right and not (isinstance(w, str) and len(w.strip()) >= 15): errors.append(f"{qid}: whyWrong is missing for option {i}")
    stem = re.sub(r"\W+", " ", q.get("stem", "").lower()).strip()
    if stem in seen_stems: errors.append(f"{qid}: same stem as {seen_stems[stem]}")
    seen_stems[stem] = qid
    for r in q.get("references", []):
        rid = r if isinstance(r, str) else r.get("id")
        if rid not in refs: errors.append(f"{qid}: unknown reference {rid}")
    for s in q.get("sources", []):
        if urlparse(s.get("url", "")).scheme != "https": errors.append(f"{qid}: source URL must be https")
    if (q.get("review") or {}).get("status") != "fact-checked":
        warnings.append(f"{qid}: not fact-checked yet")

for r in p.get("references", []):
    if r.get("url") and urlparse(r["url"]).scheme != "https": errors.append(f"reference {r['id']}: URL must be https")

qs = [q for q in p["questions"] if q.get("kind", "single") == "single"]
longest = sum(1 for q in qs if len(q["options"][q["answer"]]) == max(len(o) for o in q["options"]))
share = longest / max(1, len(qs))
if share > 0.35: warnings.append(f"Correct answer is the longest option in {share:.0%} of questions (aim for about 25%).")
pos = collections.Counter(q["answer"] for q in qs)
if max(pos.values()) - min(pos.values()) > max(3, len(qs) // 20): warnings.append(f"Answer positions are unbalanced: {dict(sorted(pos.items()))}")

text = json.dumps(p, ensure_ascii=False)
if re.search(r"lego", text, re.I): errors.append('The word "Lego" appears in the pack. Use "building blocks" instead.')
empty = sorted(subs - {q["subdomain"] for q in p["questions"]})
if empty: warnings.append(f"Subdomains with no questions: {', '.join(empty)}")

counts = collections.Counter(q["domain"] for q in p["questions"])
for l in p.get("lessons", []):
    for k in ("sections", "examples", "cases", "code", "terms", "check", "sources"):
        v = l.get(k)
        if v is None: continue
        if not (isinstance(v, list) and all(isinstance(x, dict) for x in v)):
            errors.append(f"lesson {l.get('subdomain')}: {k} must be a list of objects"); continue
        for x in v:
            u = x.get("url")
            if u is not None and not str(u).startswith("https://"):
                errors.append(f"lesson {l.get('subdomain')}: {k} link must be https: {u}")
            if "lego" in json.dumps(x).lower():
                errors.append(f"lesson {l.get('subdomain')}: {k} contains 'lego'")
c = p.get("cram")
if c is not None:
    if not isinstance(c, dict) or not isinstance(c.get("sections", []), list):
        errors.append("cram must be an object with a list of sections")
    else:
        for sec in c.get("sections", []):
            for it in (sec.get("items") or []) if isinstance(sec, dict) else []:
                for x in it.get("sources", []) if isinstance(it, dict) else []:
                    if not str(x.get("url", "")).startswith("https://"):
                        errors.append(f"cram: source link must be https: {x.get('url')}")
        if "lego" in json.dumps(c).lower(): errors.append("cram contains 'lego'")
for lab in p.get("labs", []) or []:
    if not isinstance(lab, dict) or not isinstance(lab.get("steps"), list):
        errors.append("each lab needs a list of steps"); continue
    for x in lab.get("sources", []) or []:
        if not str(x.get("url", "")).startswith("https://"):
            errors.append(f"lab {lab.get('id')}: source link must be https: {x.get('url')}")
for t in p.get("traps", []):
    v = t.get("sources")
    if v is None: continue
    if not (isinstance(v, list) and all(isinstance(x, dict) for x in v)):
        errors.append(f"trap {t.get('id')}: sources must be a list of objects"); continue
    for x in v:
        if not str(x.get("url", "")).startswith("https://"):
            errors.append(f"trap {t.get('id')}: source link must be https: {x.get('url')}")
if missing_ww: warnings.append(f"{len(missing_ww)} questions have no wrong-answer explanations (whyWrong), e.g. {', '.join(missing_ww[:3])}")
kinds = collections.Counter(q.get("kind", "single") for q in p["questions"])
print(f"{len(p['questions'])} questions | by domain: {dict(sorted(counts.items()))} | kinds: {dict(kinds)} | correct-is-longest {share:.0%} (single-answer)")

# ---- STANDARD.md checks
gaps = []
lessons = {l.get("subdomain"): l for l in p.get("lessons", []) if isinstance(l, dict)}
ex = p.get("exam", {})
for k in ("itemCount", "timeLimitMinutes"):
    if not ex.get(k): gaps.append(f"1 Exam facts: exam.{k} is missing")
if not p.get("examOwner"): gaps.append("1 Exam facts: examOwner is missing")
no_lesson = sorted(s_ for s_ in subs if s_ not in lessons)
if no_lesson: gaps.append(f"2 Lessons: no lesson for {', '.join(no_lesson)}")
for sid, l in sorted(lessons.items()):
    miss = [k for k in ("summary", "points", "traps", "tip", "examples", "terms", "check", "sources") if not l.get(k)]
    if miss: gaps.append(f"2 Lessons: {sid} is missing {', '.join(miss)}")
no_case = sorted(sid for sid, l in lessons.items() if not l.get("cases"))
if no_case: gaps.append(f"3 Real-world cases: none in {len(no_case)} lessons ({', '.join(no_case[:8])}{'...' if len(no_case) > 8 else ''})")
no_code = sorted(sid for sid, l in lessons.items() if not l.get("code") and not l.get("noCode"))
if no_code: gaps.append(f"4 Code examples: none in {len(no_code)} lessons ({', '.join(no_code[:8])}{'...' if len(no_code) > 8 else ''})")
def has_loc(q):
    return any(isinstance(r, dict) and (r.get("chapter") or r.get("section")) for r in q.get("references", []))
no_loc = sum(1 for q in p["questions"] if not has_loc(q))
if no_loc: warnings.append(f"Where to find it: {no_loc} of {len(p['questions'])} questions have no location yet (allowed when none is known; see STANDARD.md item 6)")
cards = collections.Counter(c.get("subdomain") for c in p.get("flashcards", []))
no_card = sorted(s_ for s_ in subs if not cards[s_])
if no_card: gaps.append(f"8 Flashcards: none for {', '.join(no_card)}")
tr = p.get("traps", [])
if len(tr) < 8: gaps.append(f"9 Trap patterns: {len(tr)} (need at least 8)")
if any(not t.get("example") for t in tr): gaps.append("9 Trap patterns: some have no example")
cram = p.get("cram") or {}
cram_doms = {sec.get("domain") for sec in cram.get("sections", [])}
if not cram: gaps.append("10 Cram sheet: missing")
elif not doms <= cram_doms: gaps.append(f"10 Cram sheet: no section for {', '.join(sorted(doms - cram_doms))}")
elif not cram.get("reminders"): gaps.append("10 Cram sheet: no reminders")
if ex.get("kind") == "skills":
    covered = {d for lab in p.get("labs", []) for sid in lab.get("subdomains", []) for d in doms if sid.split(".")[0] == d.lstrip("D")}
    if not p.get("labs"): gaps.append("12 Labs: skills-based exam has no labs")
    elif not doms <= covered: gaps.append(f"12 Labs: no lab covers {', '.join(sorted(doms - covered))}")
if p.get("questionStyle") == "scenario":
    short = [q.get("id") for q in p["questions"] if len(str(q.get("stem", "")).split()) < 35]
    if short: gaps.append(f"CCAR-F style: {len(short)} question stems under 35 words (e.g. {', '.join(short[:3])})")
if gaps:
    print("Standard gaps (see STANDARD.md):")
    for g in gaps: print("  -", g)
    if strict: errors.extend(gaps)
else:
    print("Meets STANDARD.md.")

for w in warnings: print("WARNING:", w)
for e in errors: print("ERROR:", e)
sys.exit(1 if errors else 0)
