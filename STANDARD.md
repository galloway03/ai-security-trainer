# Exam prep standard

Every exam pack in this trainer must include the activities below. `tools/check_pack.py` checks each one
and lists any gaps under **Standard gaps**. With `--strict`, a gap fails the check. CI will switch to `--strict` once both packs meet the standard.

## Required in every pack

1. **Exam facts.** Item count, time limit, pass mark (if published), domains and their weights, and the exam
   owner (`examOwner`). Taken from the owner's official outline or exam guide.
2. **Lessons.** One lesson for every subdomain or task statement. Each lesson has a summary, key points,
   traps, a study tip, at least one worked example, key terms, self-check questions and https sources.
3. **Real-world cases.** At least one per lesson: a real incident, ruling, study or published example. It must
   link to a source we opened.
4. **Code examples.** At least one runnable snippet per lesson. Its stored output must come from running it.
   A lesson that has nothing technical to show must say why in a `noCode` field.
5. **Practice questions.** Original questions only: no real exam questions and no copies of the owner's sample
   questions. The mix follows the domain weights. Every question has an explanation, a reason why each
   wrong option is wrong, sources, and a review status. The correct option is the longest in about
   25–35% of questions.
6. **Where to find it.** Each question points to a location in the owner's material: chapter and section for
   books, or domain and task statement for an exam guide. Locations come from the publisher's published
   table of contents. If no location is known, leave it out rather than guess; the app shows "Location not mapped yet" and the check reports how many are unmapped.
7. **Timed practice exams.** Built by the app from the pack's exam settings.
8. **Flashcards.** At least one for every subdomain or task statement.
9. **Trap patterns.** At least 8, each with a short example. Facts in them cite sources.
10. **11th hour cram sheet.** One section per domain, plus last-minute reminders. Facts cite sources.
11. **Study plan and daily check.** Provided by the app for every pack; nothing extra is needed in the pack.

## Required for skills-based exams

12. **Hands-on labs.** Packs with `exam.kind` set to `"skills"` (CCAR-F, for example) need labs that together
    cover every domain. Each lab has steps to tick off and starter code that runs without paid accounts.
    Knowledge exams (ISC2, for example) may include labs but don't have to.

## Pack-specific rules

- **CCAR-F question style.** Exam-style scenarios: a detailed stem with concrete facts (numbers, logs, limits),
  four full-sentence options of similar length, and a reason why each wrong option is wrong. The pack sets
  `questionStyle` to `"scenario"`, and the check flags stems under 35 words.
- **ISC2 question style.** The current style stays.
- **SecAI+ question style.** CompTIA-style scenarios ("Which of the following is the BEST…"). Because the exam has
  performance-based items, the pack also includes choose-two, put-in-order and match questions
  (see the question types table in `lessons/README.md`).
- **One exam per pack.** No content from one exam in another exam's pack.

## Optional

- "What changed" notes for content that is new in the latest exam version. Say how we know it's new.
