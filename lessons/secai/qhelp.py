"""Helper for writing SecAI+ questions. All questions are original: none come from CompTIA,
the exam, or the Sybex book. Style follows CompTIA's public description of the exam
(scenario-based multiple choice plus performance-based items), not any real item.

q(): one answer.  m(): choose two (or three).  o(): put steps in order.  x(): match items to choices.
"""
from sources import S
from pack_base import refs

REVIEW = {"date": "2026-12-29", "status": "fact-checked"}
_PATTERN = [2, 0, 3, 1, 1, 3, 0, 2, 3, 2, 1, 0, 0, 1, 2, 3]
_WORDS = {2: "two", 3: "three"}

class Bank:
    def __init__(self, domain):
        self.domain, self.items, self.n = domain, [], {}

    def _new(self, sub, diff, stem, expl, src, extra):
        k = self.n.get(sub, 0) + 1; self.n[sub] = k
        missing = [x for x in src if x not in S]
        assert not missing, (stem, missing)
        item = {"id": f"s{sub}-{k:03d}", "domain": self.domain, "subdomain": sub, "difficulty": diff,
                "stem": stem}
        item.update(extra)
        item.update({"explanation": expl, "references": refs(sub), "sources": [S[x] for x in src],
                     "review": dict(REVIEW)})
        self.items.append(item)
        return item

    def q(self, sub, stem, right, wrongs, expl, src=(), diff=2):
        """One answer. wrongs: three (option, why_wrong) pairs."""
        assert len(wrongs) == 3, stem
        pos = _PATTERN[(len(self.items) + int(sub.split(".")[1]) * 5) % len(_PATTERN)]
        opts = [w[0] for w in wrongs]; why = [w[1] for w in wrongs]
        opts.insert(pos, right); why.insert(pos, None)
        return self._new(sub, diff, stem, expl, src, {"options": opts, "answer": pos, "whyWrong": why})

    def m(self, sub, stem, rights, wrongs, expl, src=(), diff=2):
        """Choose two or three. rights: correct options. wrongs: (option, why_wrong) pairs."""
        n = len(rights); assert n in _WORDS and len(wrongs) >= 2 and n + len(wrongs) <= 6, stem
        total = n + len(wrongs)
        start = _PATTERN[(len(self.items) + 3) % len(_PATTERN)] % total
        step = 2 if total > 4 else 1
        slots = []
        i = start
        while len(slots) < n:
            if i % total not in slots: slots.append(i % total)
            i += step
            if len(slots) < n and i % total in slots: i += 1
        slots.sort()
        opts, why, ri, wi = [], [], 0, 0
        for p in range(total):
            if p in slots: opts.append(rights[ri]); why.append(None); ri += 1
            else: opts.append(wrongs[wi][0]); why.append(wrongs[wi][1]); wi += 1
        return self._new(sub, diff, f"{stem} (Choose {_WORDS[n]}.)", expl, src,
                         {"kind": "multi", "options": opts, "answer": slots, "whyWrong": why})

    def o(self, sub, stem, steps, expl, src=(), diff=2):
        """Put in order. steps: in the correct order. The app shuffles them."""
        assert 3 <= len(steps) <= 8, stem
        return self._new(sub, diff, stem, expl, src, {"kind": "order", "options": list(steps)})

    def x(self, sub, stem, pairs, targets, expl, src=(), diff=2):
        """Match. pairs: (item, target) where target is one of targets."""
        assert 2 <= len(targets) <= 8 and 2 <= len(pairs) <= 8, stem
        assert all(t in targets for _, t in pairs), stem
        return self._new(sub, diff, stem, expl, src, {"kind": "match", "options": [p[0] for p in pairs],
                         "targets": list(targets), "answer": [targets.index(p[1]) for p in pairs]})

def fix(bank, qid, old, new):
    """Reword one option of an existing question (used to balance option lengths)."""
    for x in bank.items:
        if x["id"] == qid:
            i = x["options"].index(old); x["options"][i] = new; return
    raise KeyError(qid)
