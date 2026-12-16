# Lesson content sources

`d1.py` holds the extra lesson content for Domain 1: explanations, worked examples, real-world cases, code, key terms and self-checks.
`d2.py` to `d6.py` do the same for Domains 2 to 6. In `d2.py` and `d3.py`, each factual claim names its source in parentheses, and made-up examples are titled "Illustrative scenario".
Each snippet in `code/` is run when the content is applied, and its real output is stored with it.

To apply after editing (needs numpy, scikit-learn, pandas and safetensors):

```
python3 lessons/apply.py d1
python3 lessons/apply.py d2
python3 lessons/apply.py d3
python3 lessons/apply.py d4
python3 lessons/apply.py d5
python3 lessons/apply.py d6
python3 tools/check_pack.py packs/isc2-ai-security-pilot.json
python3 build.py
```

Rules: every real-world case links to its source, every snippet must run as shown, and lines stay under about 76 characters so code doesn't scroll sideways.

## Cram sheet

`cram.py` holds the 11th hour cram sheet and a short example for each trap pattern. Every fact carries the
source it was checked against; items without a source are study advice. Apply it with:

```
python3 lessons/apply_cram.py
```

## CCAR-F pack

`ccarf/` builds the Claude Certified Architect – Foundations v1.2 pack. It holds only Anthropic exam content.

- `pack_base.py`: exam details, domains, task statements and scenarios from the exam guide.
- `d1.py` to `d5.py`: lessons, checked against Anthropic's docs (`sources.py`). Where the guide and the docs differ, the lesson says so.
- `q1.py` to `q5.py`: 300 original questions (81/54/60/60/45), written with `qhelp.py`. None are copied from the guide's sample questions.
- `extras.py`: flashcards, trap patterns and the cram sheet.
- `labs.py`: hands-on labs from the guide's preparation exercises, reworded. Starter code in `ccarf/code/` runs without an API key; its output is stored by running it.

```
python3 lessons/ccarf/build_pack.py
```

The pack is listed under "published" in `packs/manifest.json`, so the site offers it next to the ISC2 pack.
