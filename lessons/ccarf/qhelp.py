"""Helper for writing CCAR-F questions. Original questions only: none are copied from the exam guide's samples."""
from sources import S, GUIDE_REF

REVIEW = {"date": "2026-12-16", "status": "fact-checked"}
# Answer positions cycle through this pattern so they stay balanced without looking regular.
_PATTERN = [2, 0, 3, 1, 1, 3, 0, 2, 3, 2, 1, 0, 0, 1, 2, 3]

class Bank:
    def __init__(self, domain):
        self.domain, self.items, self.n = domain, [], {}

    def q(self, sub, scen, stem, right, wrongs, expl, src=(), diff=2):
        """wrongs: three (option, why_wrong) pairs. src: keys into sources.S."""
        assert len(wrongs) == 3, stem
        k = self.n.get(sub, 0) + 1; self.n[sub] = k
        pos = _PATTERN[(len(self.items) + int(sub.split(".")[1]) * 5) % len(_PATTERN)]
        opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]
        opts.insert(pos, right); why.insert(pos, None)
        self.items.append({
            "id": f"c{sub}-{k:03d}", "domain": self.domain, "subdomain": sub, "scenario": scen,
            "type": "scenario", "difficulty": diff, "stem": stem, "options": opts, "answer": pos,
            "explanation": expl, "whyWrong": why, "references": [GUIDE_REF],
            "sources": [S[x] for x in src], "review": dict(REVIEW)})

def fix(bank, qid, old, new):
    """Reword one option of an existing question (used to balance option lengths)."""
    for x in bank.items:
        if x["id"] == qid:
            i = x["options"].index(old); x["options"][i] = new; return
    raise KeyError(qid)

def fixwhy(bank, qid, old, new):
    """Expand a too-short why-wrong note."""
    for x in bank.items:
        if x["id"] == qid:
            i = x["whyWrong"].index(old); x["whyWrong"][i] = new; return
    raise KeyError(qid)
