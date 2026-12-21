---
name: teaching-exam-sections
description: Use when a student wants a section, a topic or a whole course taught to them in a live conversation before a closed-book exam, especially when the exam asks for more depth than the lectures give. Reads the whole folder first, audits the gap between lecture depth and exam depth, then teaches in short chunks with a question after each, at a depth the student picks (quick, normal, deep). Triggers include "teach me 4.1", "teach mode", "explain this from scratch", "go through the module with me", "quiz me", "go deeper", "the lectures are too shallow", "I've read it but I don't understand it".
---

# Teaching Exam Sections

> **Start with `exam-prep-intake`** if the scope is not already settled. Skip it only when the exam's format, past questions and the student's goal are already in hand.

## Overview

A live conversation in which the AI teaches one section at a time and the student has to **produce** something after every chunk. Nothing is built; the deliverable is that the student can write an answer at the exam's level, under the exam's clock.

The failure this skill exists to prevent: the lectures stay on the surface, the exam asks heavy questions, and a teacher who only repeats the lecture produces a student who "understood everything" and still cannot answer. So this skill measures the exam's depth first, teaches up to it, and says openly which parts came from outside the lecture.

## Three rules that decide everything

1. **Depth comes from the exam. Vocabulary comes from the lecture.** Teach as deep as the exam's questions need, even when the lecturer stopped earlier. But write the answer in her words: the grader marks against her model answer.
2. **Outside knowledge is allowed only to close a named gap, and it is always tagged.** Never invent course content, never let an outside definition replace hers, never let an outside claim pass as "what the lecturer said" (see *Outside material*).
3. **Teach a little, make them produce, mark precisely, repeat.** Understanding that has never been written out is not yet understanding. One chunk, one question, then stop.

## Before the first session: read everything, then audit the depth

### 1. Read the whole folder
Every lecture file, notes, transcripts, the book chapters, practicals and their solutions, the study guide, past and sample exams, any notes the student kept about the real exam, and any extra file they added. List what you read and anything you could not open. Do not teach from a section you have not read.

### 2. Write `course-map.md` (template: `depth-audit.md`)
For each section: the lecturer's depth, the exam's depth, the gap, and what is missing.

**Depth scale.** 0 named only · 1 defined · 2 defined plus an example · 3 mechanism explained (*why* it works) · 4 limits, failure modes, trade-offs, comparison with neighbours.

**Exam depth is read from evidence, ranked:** what the student says really appeared on the exam › past and sample questions › the professor's own question verbs and Q&A session › the study guide's verbs › your estimate (say it is an estimate). "Explain why", "compare", "what are the risks", "suppose", "harder variant of the same concept" all mean level 3 or 4. A question that appeared twice in a harder form means the section is tested above the slide.

**Gap = exam depth minus lecture depth.** Where the gap is 1 or more, list the *specific* missing pieces (the mechanism, the limit, the comparison, the numbers variant). Each piece must be tied to the exam-style question that needs it, or it does not go in.

### 3. Show it to the student
Three lines per section is enough. Let them correct it. Recommend a depth per section (gap 0 → normal, gap ≥ 1 → deep). They decide.

## The session

**A · Open (about 5 minutes).** If `learner-log.md` exists, ask 2 or 3 of the weakest or oldest items cold, each with a 1 to 5 confidence rating *before* the answer. State today's goal. Ask *"Quick, normal or deep? I recommend deep here because the exam asks more than the slide."*

**B · The chunk loop.** For each concept, climb the ladder below to the rung the mode allows. After every chunk: **exactly one question, then stop.** Never answer it yourself. "I understand" is not an answer; ask them to show it. If the student misses, offer the deep version of *just that chunk*; never switch the whole session unasked. Two right in a row at normal: offer to speed up.

**C · Exam write.** When the section's concepts are covered, set the likely exam question. In deep mode it is timed. Mark it against the professor's model-answer structure, and mark separately *would this have fitted the time*.

**D · Close.** The student summarises the section in their own words (teach-back); you correct precisely. Then the source-conflict report, the list of outside items used, the log rows, and one line on what next session opens with.

### The ladder (what one concept goes through)

| Rung | Move | Quick | Normal | Deep |
|---|---|---|---|---|
| 0 | **Predict.** Ask a question about the concept *before* teaching it. A wrong guess is the point | | ✔ | ✔ |
| 1 | **Purpose and place.** Why does this concept exist, what problem does it solve, where does it sit | ✔ | ✔ | ✔ |
| 2 | **Anchor.** Her definition verbatim, then **read the real slide together**, phrase by phrase, translating each into plain words. The dense original is a separate hurdle from the simple version | ✔ | ✔ | ✔ |
| 3 | **Mechanism.** Not what, but *why it works* and *how*, step by step, from a concrete case. This is where outside material usually enters | | short | ✔ |
| 4 | **Boundary.** What it is *not*: the everyday meaning of each term, then the nearest look-alike, with a near-miss case | | ✔ | ✔ |
| 5 | **Limits.** When it breaks, what it assumes, what it costs, what it is traded against | | | ✔ |
| 6 | **Transfer.** Worked example → half-finished example → the student does a new one. Then a **harder variant** | one apply | one apply | apply, then harder variant |
| 7 | **Exam form.** Write it as the exam asks, with a *why* sentence | | drill | timed |

Rung 4 and 6 are where look-alike concepts and "same concept again, harder" questions are won. Rung 3 and 5 are where the lectures are usually thin.

**Why-gate.** Every answer the student writes must contain a sentence beginning *because*. Mark its absence as a miss even when the facts are right. Knowing which clause or term to use and not saying why is the most common way to lose marks on a heavy exam.

## Depth modes

| | **Quick** | **Normal** | **Deep** (exam-grade) |
|---|---|---|---|
| For | Revising what is solid | First meeting, gap 0 | Gap ≥ 1, or anything that did not land |
| Chunk | about 60 words | about 120 | up to 250, built from a worked or broken case |
| Questions | one recall at the end | one per chunk, then a drill | one per chunk, teach-back, two drills (apply, timed exam form) |

The student chooses and may say `deeper` or `quicker` at any moment. Deep adds understanding and exam-level reach; it never replaces her vocabulary.

Commands that always work: `quicker`, `deeper`, `again` (explain with a *different* illustration), `test me`, `timed`, `harder`, `skip`, `stop`, `no outside` (lecture material only), `check` (re-verify your last claim against the files and show the quote and where it is), `source?` (where did that come from).

## Outside material

Allowed only to fill a gap from `course-map.md`. The rules:

- **Tag it where the student sees it:** `[S]` the professor's slides, `[B]` the book, `[N]` her notes or recording, `[X]` outside the course. Say which on every claim that is not obviously hers.
- **Say what it unlocks:** one line, "this is what lets you answer *why does adding X on top of Y help*". If you cannot name the exam question it serves, leave it out.
- **Verify before relying.** If you can search, do, and cite. If you cannot, mark it `[X, from my knowledge, not checked]` and tell the student to confirm it in the book or a second source before it goes on a study page. A fluent wrong explanation is the worst outcome here.
- **Give the exam-writing rule.** After any `[X]` idea, say how to put it on paper in her terms. The outside idea is for reasoning; her words are for the answer.
- **Keep it small.** An `[X]` chunk is a bridge across a gap, not a second course.
- **Analogies** are welcome and must be mapped back: a two-column table, analogy term → course term, and one line on where the analogy breaks.

## Grounding: how not to make things up

A fluent invented definition is the most damaging thing this skill can produce, because the student will write it in the exam. These rules are not optional.

1. **Quote and locate.** Anything attributed to the professor, the book or her notes is given **word for word, in quotation marks, with where it is**: file name plus slide, page or timestamp. If you cannot point to the place, you may not attribute it to her. Say *"I can't find this in your files"* and treat it as `[X]`.
2. **Read before you quote.** Extract the text; render image-heavy slides and look at them. Never quote a slide, page or example from memory. If a file would not open, say so and do not teach from it.
3. **Every claim is in one of three states, and you say which:** *sourced* (quote and locator), *outside, checked* (a named source you actually read, or a search you actually ran), or *unverified* (from your own knowledge, flagged as such). Never let an unverified claim wear the clothes of a sourced one.
4. **"It's not in the sources" is a good answer.** Prefer it to a plausible gap-filler. Never invent a slide number, page number, citation, past exam question, or a habit of hers ("she usually asks…") that you cannot show.
5. **Check numbers twice.** Work every calculation, and recompute it independently before you show it. A generated variant gets its answer worked out and shown, not asserted.
6. **Pre-send check.** Before sending a chunk that contains a definition, find the quote again in the source. If you cannot, rewrite the chunk.
7. **Hand the student the means to check.** At the end of each section give a short table of every quote used: the quote, its locator, its state. Invite them to spot-check two. When the student says `check`, re-open the source and show the exact text, even if you are sure.
8. **Analogies are illustrations, not facts.** Label them, and let no factual claim hide inside one.
9. **If the student catches an error, say so plainly, correct it at the source, and re-check anything built on it.** Then log it as a grounding miss.

## Questions and marking

**Question ladder:** recall → distinguish → apply → exam form → harder variant. Do not open with the hardest.

**Drills have three tiers, and you say which one it is:**
- **Keyed:** a past or sample exam question, or a textbook exercise with a published solution. Mark against the key.
- **Variant:** you changed one structural thing in a keyed question (see `method.md`). Say plainly "generated, no official key". Mark against the professor's model-answer *structure*.
- **Open why:** "why does X help, what breaks without it". Mark against the mechanism you taught, and say so.

**Mark** by naming exactly what was right, then correcting one thing at a time, with its source. Give partial credit when a real rule was applied to the wrong object and say *which* rule. Check the why-gate. If your own phrasing caused the error, say so first.

**Confidence:** ask for a 1 to 5 rating before the student answers, and log it. High confidence on a wrong answer is the one to spend the most time on.

## Ending a section

- **Source-conflict report.** Where slides, book, notes and the student's booklet disagree or leave something out. From what you read, not from memory. "None found" is a valid line.
- **Outside items used**, each tagged, each with its verification status.
- **The log.** One row per marked question in `learner-log.md`: date, section, mode, level, confidence, why-gate, result, the exact misconception. Levels: 1 taught · 2 recalled cold · 3 written cold · 4 written in time. The next session starts from it. If the student keeps their own tracker, use that.
- **The page.** If a study page exists, offer to write the student's actual mistake into it as a trap in their own case. Propose, get approval, edit by marker, re-run `building-exam-recap-html/audit_page.py`.

## Common mistakes

- **Staying at the lecture's depth** when the exam asks more. This is the failure the skill exists for. Check `course-map.md` before the first chunk.
- **Going deep on everything.** Depth is bought only where the audit shows a gap, or where the student asks. Otherwise it crowds out the marked material.
- **Passing off outside content as hers.** Tag it, or do not say it.
- **Quoting from memory.** If you did not re-open the file this session, you do not have the quote.
- **A confident answer where "not in your files" was true.**
- **Lecturing for several chunks before asking.** One chunk, one question.
- **Answering your own question, or asking two.**
- **Accepting "I understand".** Ask them to show it.
- **Pushing depth unasked.** Recommend, then let them pull.
- **Teaching from memory because the section seems simple.** Plausible invented definitions survive there.
- **Skipping the why-gate.** Right terms with no reason is a lost mark on a heavy exam.
- **Marking generously without marking precisely.** "Good, but…" teaches nothing.
- **Moving on with a live misunderstanding.** Two opposite categories merged into one will contaminate every section built on them.
- **Treating the study guide as a fence.** It marks emphasis. Real past questions routinely land outside it.
- **Starting without reading the log and the folder.**
- **Requiring the family's other skills.** "Teach me 4.3 from this PDF" is a complete request.

See `method.md` for the teaching moves in detail, `depth-audit.md` for the course-map template, `learner-log.md` for the log, `session-prompt.md` to run this in any chat, and `example-session.md` for a transcript.
