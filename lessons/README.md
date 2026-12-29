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
- `cases.py`: one real-world case per lesson (each links to a source that was opened) and the code examples for lessons other than 1.1 and 1.5. `build_pack.py` merges them into the lessons and adds each case's source to the lesson's sources.

```
python3 lessons/ccarf/build_pack.py
```

The pack is listed under "published" in `packs/manifest.json`, so the site offers it next to the ISC2 pack.

## CompTIA SecAI+ pack

`secai/` builds the CompTIA SecAI+ (CY0-001) pack. It holds only SecAI+ content.

- `pack_base.py`: exam details from CompTIA's SecAI+ page, the four domains and 15 objectives from the exam
  objectives (document version 2.0), and the Sybex study guide chapter for each objective.
- `sources.py`: every source the lessons, questions, labs and cram sheet cite.
- `d1.py` to `d4.py`: one lesson per objective, each with a real-world case and a runnable code example.
- `q1.py`, `q2a.py`, `q2b.py`, `q3.py`, `q4.py`: 500 original questions (85/200/120/95), written with `qhelp.py`.
- `labs.py`: four hands-on labs. Starter code in `secai/code/` runs with Python only.
- `extras.py`: flashcards, trap patterns and the cram sheet.

```
python3 lessons/secai/build_pack.py
```

## Question types

Every question has `id`, `domain`, `subdomain`, `stem`, `options`, `explanation`, `references` and `sources`.
`kind` sets how it's answered (leave it out for a normal single-answer question):

| kind | `answer` | Notes |
|---|---|---|
| `single` (default) | index of the right option | `whyWrong` has one entry per option, `null` for the right one |
| `multi` | list of 2 or more right indexes | The app says "Choose N"; all-or-nothing scoring |
| `order` | not used | `options` are stored in the right order; the app shuffles them |
| `match` | one `targets` index per option | `targets` lists 2–8 choices shown in each dropdown |

In `secai/qhelp.py`, `q()` writes single-answer questions, `m()` choose-two or choose-three, `o()` ordering
and `x()` matching questions.
