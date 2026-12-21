# building-exam-booklets

Six **skills** for [Claude Code](https://claude.com/claude-code) and the Claude chat app that turn a university course's own materials into exam-ready study assets for **closed-book, open-question exams graded against the professor's model answers**:

0. **`exam-prep-intake`** — the front door. Builds nothing. Reads your course folder, asks **one round of at most four questions** (what to build · what the exam is actually like · short answers, long, or both · should the topics be linked to each other), works out *this* professor's answer shape from their own question wording, then hands off to whichever skill below fits. Start here unless you already know exactly what you want.

1. **`building-exam-booklets`** — turns slide decks, lecture notes, transcripts, and study guidelines into a single colour-coded, exam-ready **Word booklet** (`.docx`) you read instead of the slides.
2. **`building-exam-reference-html`** — turns a topic of that (already-built, possibly hand-edited) booklet into a standalone, interactive **HTML study page** — clickable worked examples, a theme toggle, a purpose index — for the final review pass before the exam.
3. **`building-exam-recap-html`** — compresses that page into a **fast-recap layer**: one short page per module plus a merged all-modules page, for the fifth pass and the morning of the exam.
4. **`building-exam-answer-layer`** — turns that recap into **writing practice**: a compact, writable exam answer above every question with the full one collapsed beneath, plus a trigger sheet mapping question phrasing to the framework it wants.

**That numbering is a dependency order, not a route you have to walk.** Its full form: build the booklet first, study from it (editing it yourself in Word as you go), turn whichever topics you want into a browsable HTML page, compress that into a recap you can re-read in minutes, and add the answer layer once the problem stops being *knowing* the material and becomes *writing it fast enough*.

But plenty of real situations skip most of it. A student two days from a resit, who already understands the material, wants one recap-with-answers per topic and nothing else. That is a valid route, and picking it is what skill 0 is for.

**Learn → browse → re-read → rehearse.** Each of those four assumes the one before it is done.

5. **`teaching-exam-sections`** — the odd one out, and the one you may reach for most. It builds nothing. It reads your whole folder, works out how much *deeper the exam is than the lectures*, then **teaches you in a live conversation** up to the exam's depth: one short chunk, one question, marked precisely, repeat. You choose quick, normal or deep. Use it at any point, on any section, with or without the other four.

**Two HTML versions, and you pick per topic:**

| | `building-exam-reference-html` | `building-exam-recap-html` | `building-exam-answer-layer` |
|---|---|---|---|
| **For** | Learning a topic properly | Re-reading a topic you already know | Writing it fast enough on the day |
| **Reading pass** | 1st–3rd | 4th and later, exam morning | Last week, once the content is solid |
| **Solves** | "I don't understand this yet" | "Re-reading takes too long" | "I know it, I just can't write it in six minutes" |
| **Depth** | Full explanation, worked examples, self-tests | One line per section, then the details you actually forgot | Both: a compact writable answer on top, the full one collapsed underneath |
| **Built** | Section by section, with your approval each time | Compressed from the finished full page | Derived question by question from the answers already there |

You do not have to choose once and for all, and you do not have to build all three. With time to spare, build the full page for every topic, add the recap layer for the topics you keep re-reading, and the answer layer if the clock turns out to be the real constraint.

**With the exam close, merge the last two and skip the first.** One recap-plus-answer-layer file per topic — compact answer on top, full answer collapsed underneath — is usually the right single artifact, because two files per topic means every correction has to be made twice and you end up trusting neither.

## 0. `exam-prep-intake`

The expensive failures in this family are not bad writing, they are **building the wrong artifact**: a full reference page for someone who only wanted a recap, an answer layer shaped like a different professor's marking scheme, forty pages of software instructions for an exam written by hand on paper. Each costs hours and stays invisible until you say "that is not what I meant."

So this skill spends one round of questions first.

- **Reads the folder before asking anything.** Topic structure, which source types exist, whether a transcript is there, whether different topics have **different professors**, and what study assets already exist. Anything it can detect, it does not ask. It reports what it found in three lines so you can correct a wrong reading before it costs anything.
- **Asks at most four questions.** What should I build (Word booklet · full HTML page · recap with compact answers · nothing, just teach me) · tell me about the exam, including anything you remember from a previous sitting · how long should an answer be · do you want the topics connected to each other, or to another course you are sitting the same month.
- **Derives the answer shape from the professor**, from their own question verbs and any published model answer, rather than importing one from another course. If one paper covers two lecturers, it builds two shapes.
- **Ranks the plan** by confirmed past questions first, then the lectures, then the study guide's emphasis — and says plainly what it would cut if the exam is close.
- **Builds one section, stops, and waits** for your approval before doing the rest.

It also settles the scope questions the folder raises rather than the ones a template would: whether the practical sessions' **software is examinable** (usually it is not, in which case the technique stays and the tool goes), and whether an existing hand-edited booklet is the source of truth.

**Use:** open Claude Code in your course folder and say *"help me study for this exam"*, or invoke `/exam-prep-intake` directly.

## 1. `building-exam-booklets`

Every explanation is written in course terminology, always followed by an example, with confirmed exam questions answered inline.

- Maps the course folder (slides, lecture notes, `Voice.rtf` recordings, handbook chapters, practicals, study guidelines, past Q&A).
- Reads the **study guidelines** (learning goals → exam questions) and the **Q&A / exam-info session** (grading rules + confirmed questions).
- **Learns image-heavy slides** (frameworks, diagrams, canvases) and explains them in prose instead of skipping them.
- Diffs slides vs lecture **notes** vs the **voice recording** so nothing examinable is missed.
- Writes it lecture-by-lecture in a colour-coded format (banners, section numbers mirroring the lecture, Define → Explain → Example, professor's-note and exam-flag callouts).
- Builds the `.docx` with a self-contained `python-docx` engine and verifies the output.
- **After handoff, the booklet becomes your own document.** Once you start hand-editing it in Word across study sessions, Claude switches to read-only: it builds a plain-text mirror to re-read what you actually have, and never writes to the `.docx` again. Later sessions become recurring audit passes — re-teaching a topic against the real slides, adding a full step-by-step **DEPTH** block under any section that turned out too compact to actually learn from, and flagging real gaps.

**Use:** open Claude Code in the folder with your course materials and say *"build an exam booklet for this course"*, or invoke `/building-exam-booklets` directly.

## 2. `building-exam-reference-html`

Once a booklet topic is solid, turn it into a page you actually read on your laptop the night before the exam.

- Works section by section **with you** — teaches or clarifies a subsection, proposes a short version, waits for your approval, only then writes it. Never dumps a finished page unprompted.
- Reads the booklet read-only (same mirror discipline as above) and cross-checks against the real slides/notes whenever they're available — the booklet is a compiled artifact, not automatically ground truth.
- Adapts example style to the content: **procedural** topics (SQL, formulas, calculations) get one full worked example per variant, in the exact real-world "formula" the grader expects; **theoretical** topics (frameworks, definitions, theory comparisons) get one applied/classification example per concept that's easy to confuse with another, plus compare/contrast tables and short self-tests.
- Standard page shape: numbered nav chips, a purpose index, a consistent colour-coded callout taxonomy, clickable `<details>` blocks for every worked example, light/dark theme toggle, and a wide reading column (`max-width: ~1240px`) so the text isn't a thin strip you have to zoom into on a laptop. Because `max-width` is a ceiling rather than a fixed width, the phone layout is unchanged.
- Runs a mandatory end-of-topic audit — checks heading numbering is sequential and unbroken, and diffs the source's section list against the HTML — since an ordinary edit can silently orphan a section under the wrong heading.

**Use:** once a topic exists in your booklet, say *"turn Topic 3 into an HTML reference page"*, or invoke `/building-exam-reference-html` directly.

> Once that page is solid, skill 3 compresses it into a re-read layer — see below.

## 3. `building-exam-recap-html`

The full page is where you *learn* a topic. By the fifth pass you don't need the explanation any more — you need the eight lines that fire the whole module back into your head. That's this skill.

It produces one condensed page per module plus a merged all-modules page, and its governing rule is that **compaction is subtraction of prose, never of gradable content**. What gets cut is connective tissue — build-up sentences, an idea phrased twice, the paragraph wrapped around an anecdote. What survives untouched is anything a grader could ask for.

How it compresses:

- **A "spine" opens every module** — one line per numbered subsection, stating that section's single load-bearing claim. Read the spine; drop into a section only when a line doesn't fire.
- **Prose becomes term → gloss rows** — bold term, one-line gloss. Characteristics, constraints, criteria, phases, framework components. The biggest space win, and it reads faster than the prose did.
- **Anecdotes shrink to their trigger phrase.** The professor's stories are memory anchors, so they stay — as a clause, not a paragraph.
- **Practice questions collapse to one-line answer skeletons** — the moves, arrow-separated, structural verbs bolded.
- **Tables stay at full size.** They're already the fastest thing on the page, and in this kind of exam each row is usually its own gradable point. Cutting rows buys no time and costs marks.
- **Denser typography than the full page**, so you can feel which pass you're on — but the same colour-coded flags, so confirmed-question markers and exam traps stay recognisable across both versions.
- **What refuses to shrink gets ranked instead.** Some topics stay long because their sources are long. When a topic ends up dense out of proportion to its exam weight, the fix is not cutting it, it's a **triage block at the top**: a tier to *write cold*, a tier to *recognise*, and a tier to *read once and skip on the last pass*, each with a minute budget. "This is too much content" is almost always a reading-order complaint, not a length one — a topic worth a single exam question can still deserve eight sections, as long as the page says which three matter.
- **Optionally, the topics get linked to each other** — a short per-section strip naming what the same idea is called elsewhere in the course, plus one shared table of **terms that mean different things in different topics**. That table is worth more than it looks: a word carrying two technical meanings in two topics is a silent mark loss, because the wrong sentence still reads perfectly fluently.

It's built as **content fragments plus a small assembler** holding the shared CSS and the merge, so the per-module files and the merged file can't drift apart.

The end-of-topic audit is **a script you re-run on every topic, not an eyeball pass** — tag balance, collapsible depth, whether every internal link resolves, section numbers sequential with no gaps, and stray closing tags inside label spans. That distinction is not pedantry: on a real six-topic project the script caught a duplicated `</b>` that a careful read had already missed twice, and a heading that had silently merged two numbered sections into one. A page built carefully still needs checking mechanically.

**That ratio is information, not decoration.** From a real 5-module project-management topic:

| File | Sections | vs full page |
|---|---|---|
| `Module1_Recap.html` | 1.1–1.8 | 56% |
| `Module2_Recap.html` | 2.1–2.5 | 65% |
| `Module3_Recap.html` | 3.1–3.5 | 55% |
| `Module4_Recap.html` | 4.1–4.4 | **71%** |
| `Module5_Recap.html` | 5.1–5.6 | 64% |
| **`ALL_Recap.html`** | **1.1–5.6** | **62% — 38% shorter overall** |

Module 4 barely compressed, and that's the point: it was earned-value calculations, a solved worked example and fixed step-lists — content that was already at minimum size. A module that refuses to shrink is telling you it was dense to begin with. Forcing every module to the same ratio would mean over-cutting that one.

**One caveat on that table, and it is easy to get wrong.** Those figures are for a *pure* recap. The moment you merge `building-exam-answer-layer` into the same file — which is the sensible thing to do, and what the table in the intro recommends — the result is **larger** than the page it came from, because it now carries a compact answer, the full answer and the drills. Quoting a compression ratio there is actively misleading. Report band count, word count, section count and audit results instead.

**Use:** once a topic's full HTML page is finished, say *"make a shorter recap version of this"* or *"merge the modules into one recap page"*, or invoke `/building-exam-recap-html` directly.

## 4. `building-exam-answer-layer`

The recap tells you what is true. It still does not tell you what to **write** when there are 28 questions and 180 minutes.

This skill adds two things to a finished page. Every question and every worked exercise gains a compact **`⚡ Exam answer`** band at the top: telegraphic, aligned columns, keyword-dense, the example kept, stamped with a realistic `~N min` and what is actually graded. The answer that was already there is not deleted, it moves into a collapsed **`▸ the long version, for learning`** underneath. The page becomes two-speed: learn from the long version once, then only ever re-read the compact one.

The file also gains a collapsed **`⚡ Trigger sheet`** at the top, mapping *how a question is phrased* to *which framework to reach for*, with a link that opens the full answer.

What makes it work:

- **It starts from the exam's real logistics.** Question count, duration, marks per question, pages. The minutes-per-question figure that falls out is the specification for how long every band may be. Without it, "compact" is just another opinion about length.
- **The band order comes from *this* professor, and is never imported.** Their question verbs dictate it: *"in your own words explain … how is it constructed … why does it matter … suppose … give a concrete example … what are the risks"* is a specific order, and another lecturer's verbs give a different one. If the course publishes named question styles — *reproduce / relate / translate to an example / apply the technique* — every band gets tagged with which one it is, because each wants a different answer. Any published model answer is treated as the marking structure: if the official solution is laid out in three numbered steps, three numbered steps is the format. **One paper covering two lecturers gets two shapes.**
- **It gives you an answering order, not just a per-question budget** — a triage protocol at the top of the trigger sheet, described in full below.
- **Compact answers are derived, never rewritten.** A separately authored short answer drifts from the long one and the student stops trusting both.
- **Bands are deliberately over-provisioned, ordered so the cut comes from the bottom.** The framework's own words go at the top and the polish at the end, so stopping two thirds of the way down still leaves a scoring answer. Give the student something to cut rather than something to run out of.
- **Time estimates are per question, from counting graded elements.** A definition is 3 minutes; a draw-plus-apply is 10. A flat number makes every band the wrong length.
- **The example always survives.** In an exam graded against model answers it carries its own mark. Shorten it, never drop it.
- **The trigger sheet's left column is phrasings, not concept names.** *"Why does this keep going wrong"*, not *"root-cause analysis"*. A sheet keyed on concept names is a glossary, and the student did not need a glossary.

It also says the honest thing out loud: you rarely have to detect a framework from nothing, because most questions name the tool. That sentence removes more anxiety than the sheet itself does.

### The answering order, and how to run it in the room

A per-question budget tells you how long each answer may be. It does not tell you **which question to write first** — and on a paper with more questions than time, that is the decision that sets the mark. The failure this skill exists to prevent is not ignorance. It is three beautiful answers and ten blank boxes.

So the trigger sheet opens with a triage grid. **Where your course already taught a prioritisation framework, the skill reuses that one** — a PICK chart, an effort-impact matrix, a payoff matrix — rather than inventing a scheme. A grid you can already draw from memory under pressure costs you zero extra revision, which is the entire point. The two axes become:

- **Payoff** → how many marks the question carries
- **Ease** → how fast and confidently *you* can write it

|  | **Easy for me** | **Hard for me** |
|---|---|---|
| **High marks** | **I · IMPLEMENT** → do **first** | **C · CHALLENGE** → do **third**, with a time cap |
| **Low marks** | **P · POSSIBLE** → do **second**, cheap and fast | **K** → do **last**, never blank |

**Adjustment 1: you never actually kill.** This is the important one. In process redesign, Kill means *don't do it*. In an exam a blank box scores **zero, guaranteed**, and two correct keywords beat an empty box. So that quadrant gets renamed **"minimum viable answer"**: ninety seconds, the framework's name plus three or four keyword bullets, move on. It is the only quadrant where the borrowed framework's rule has to change, and a student who isn't told will follow it off a cliff.

**Adjustment 2: the real axis is marks per minute.** Payoff and ease are not two things you weigh separately — they **divide**. A 5-mark question you can write in 4 minutes beats a 10-mark question that will take you 25. That is also why Implement goes first rather than merely early: it is the only quadrant that wins on *both* axes at once, so it is strictly the best use of your freshest thinking.

**How to run it, in the room:**

- **The opening minutes are not writing minutes.** Read every question and mark a letter in the margin. Answer nothing yet. Budget 5 minutes, or 8 to 10 on a long paper. This is the highest-value time on the whole exam, and it is what stops you discovering an easy high-mark question with twenty minutes left.
- **Write the mark value next to each question** if the paper prints them, plus a rough **minute budget** per section: *(total minutes − scan time − mop-up window) ÷ sections*. Do that arithmetic on the paper, not in your head.
- **Then answer I → P → C → mop up the K's.**
- **Put a hard cap on every C.** When the cap hits, stop **mid-answer**, leave a few lines of blank space, and move on — you come back in the mop-up window. One uncapped Challenge question that eats forty minutes has quietly killed two other answers, and that is the most common way a well-prepared student loses a paper.

**Use:** once a topic's recap is solid, say *"I can't write these fast enough, make a compact exam-answer version"*, or invoke `/building-exam-answer-layer` directly.

## 5. `teaching-exam-sections`

The other four assume the problem is that your material is in the wrong *shape*. Sometimes the problem is that the **lectures are shallower than the exam**: they name things and move on, and the exam asks *why*, *compare*, *what breaks*, and the same concept again, harder. Reading the slides a third time cannot fix that, and a teacher who only repeats the slides makes it worse.

This skill builds nothing. It runs a **live conversation** that teaches one section at a time, up to the depth the *exam* needs. Its three rules:

1. **Depth comes from the exam; vocabulary comes from the lecture.** Teach as deep as the questions demand, but write the answer in the professor's words, because that is what is marked.
2. **Outside knowledge only to close a named gap, always tagged** `[S]` slides · `[B]` book · `[N]` her notes · `[X]` outside the course, with its verification status. An outside idea never replaces her definition.
3. **Teach a little, make the student produce something, mark precisely, repeat.** One chunk, one question, then stop.

**Before the first session it reads the whole folder** (every lecture, note, transcript, book chapter, practical, sample exam, and any extra file) and writes a **course map**: for each section, how deep the lecture goes, how deep the exam goes, the gap, and the specific missing pieces, each tied to an exam-style question that needs it. Exam depth is read from evidence, ranked: what you say really appeared on the exam, then past and sample questions, then the professor's question verbs, then an estimate it labels as one. You see the map and correct it before any teaching starts.

**One concept climbs a ladder**, as far as the depth mode allows: predict (a guess before teaching) → purpose → her definition, then *read the real slide together phrase by phrase* → mechanism (what, how, **why**, what breaks) → boundary (what it is not, the nearest look-alike, a near-miss case) → limits and trade-offs → transfer (worked, half-finished, solo, then a *harder variant*) → write it as the exam asks.

**You choose the depth, and can change it mid-session.** It recommends from the course map; you decide.

| | Quick | Normal | Deep (exam-grade) |
|---|---|---|---|
| For | Revising what is solid | A section the lecture covers as deep as the exam | Any section where the exam goes beyond the lecture, or anything that did not land |
| Chunk | ~60 words | ~120 words | up to 250, built from a worked or broken case |
| Questions | one at the end | one after every chunk, then a drill | one after every chunk, teach-back, two drills including a timed one |

**The why-gate.** Every answer you write must contain a sentence starting *because*. Naming the right clause or term without saying why is marked as a miss, since that is how marks are lost on a heavy paper.

**Honest drills.** Each drill is labelled *keyed* (a real past or sample question, marked against its key), *variant* (the AI changed one structural thing, no official key, marked against the professor's answer structure) or *open why* (marked against the mechanism it taught).

**It does not make things up, or tries hard not to.** Anything it attributes to the professor, the book or her notes must be quoted word for word with the file and the slide or page it came from; it must re-open the file rather than quote from memory; and every claim is stated as *sourced*, *outside and checked*, or *unverified*. "It's not in your files" is treated as a good answer. It works every calculation twice, you can type `check` at any moment to make it re-open the source and show the real text, and each section ends with a table of every quote used so you can spot-check two. No AI is immune to inventing things, so this makes errors catchable rather than impossible: verify what you will write in the exam.

**It remembers.** After every marked question it appends a row to `learner-log.md`: section, level reached (taught, recalled cold, written cold, written in time), your confidence before answering, whether you gave a why-sentence, and the exact misconception. The next session opens by asking the weakest items cold. *Confident and wrong* and *right with no reason* are the two patterns it chases first. Each section ends with a **source-conflict report** and a list of every outside item used.

**Works in any chat.** `session-prompt.md` is the whole method as one prompt you paste into Claude, ChatGPT or Gemini, with folder access or your files uploaded. `method.md` lists the teaching moves in detail (predict first, contrasting cases, worked-faded-solo, bug hunt, teach-back with a confused novice, mapped analogies, interleaving, confidence rating). `example-session.md` is a short transcript on an invented course.

**Use:** say *"teach me 4.1"*, *"teach mode"*, *"the lectures are too shallow, go deeper"*, or invoke `/teaching-exam-sections` directly. It works standalone; a folder of course files is a complete starting point.

## Install

This is instructions *for Claude*, not a standalone app. Pick the route that matches how you use Claude.

### In a Claude app that can open a folder on your computer (simplest)

If your Claude app lets you **give it access to a folder**, you need no upload and no install:

1. Put your course files in one folder.
2. Put the skill in that folder too: either `teaching-exam-sections.zip` (from `./build-zips.sh`, or zip the folder yourself) or the unzipped `teaching-exam-sections/` folder. Unzipped is the more reliable of the two.
3. Give the app access to that folder, open a chat, and say: *"Read the teaching-exam-sections skill in this folder, then read all my course files and teach me section 1.3, deep."*

The AI reads your course files and the skill straight from the folder, and it can also **save the learner log into the folder**, which the plain chat app cannot. This route was reported to work by the repo's author; it depends on your app's folder feature, so if the skill does not seem to be followed, tell the AI to open `SKILL.md` and follow it step by step.

### In the Claude chat app (claude.ai), with uploads

No Claude Code needed. Skills can be uploaded as ZIP files on Free, Pro, Max, Ultra and Team plans ([Anthropic's help page](https://support.claude.com/en/articles/12512180-use-skills-in-claude)).

1. Build the ZIPs: `./build-zips.sh` (one per skill, written to `dist/`), or zip a skill folder yourself with the folder itself as the ZIP's root.
2. In **Settings > Capabilities**, turn on *Code execution and file creation*.
3. Open **claude.ai/plugins**, click **Add**, then **Upload plugin**, and choose a ZIP. (If your sidebar says *Customize*: Customize > Skills > **+** > *Create skill* > *Upload a skill*.) Menu names change; the help page above is the source of truth.
4. **The chat cannot see your computer's folder.** Create a **Project**, upload your course files into it (slides, notes, book chapters, sample exams, and your notes on what really appeared on the exam), and chat inside the project. Start with `teaching-exam-sections.zip`.
5. Skill not triggering? Say *"use the teaching-exam-sections skill"*, or skip installing and paste `teaching-exam-sections/session-prompt.md` into the project's instructions. That carries the same method and also works in ChatGPT or Gemini.

Limits to know: a chat project may retrieve pieces of long files instead of reading all of them (ask it to list what it read); the chat cannot write the learner log to your disk (ask it for the rows at the end and keep them yourself, or use the folder route above); the skills that build `.docx` and HTML files need file creation switched on.

### In Claude Code

You need [Claude Code](https://claude.com/claude-code).

```bash
git clone https://github.com/Momi1370/building-exam-booklets.git
cp -R building-exam-booklets/exam-prep-intake            ~/.claude/skills/   # the front door: install this one first
cp -R building-exam-booklets/building-exam-booklets       ~/.claude/skills/
cp -R building-exam-booklets/building-exam-reference-html ~/.claude/skills/
cp -R building-exam-booklets/building-exam-recap-html     ~/.claude/skills/
cp -R building-exam-booklets/building-exam-answer-layer   ~/.claude/skills/
cp -R building-exam-booklets/teaching-exam-sections       ~/.claude/skills/
```

Then start (or restart) Claude Code — it auto-discovers any folder in `~/.claude/skills/`.

Install only what you need — the six are independent folders (but every other skill points back to `exam-prep-intake`, so install it unless you already know exactly what to build). The booklet skill stands alone; `building-exam-recap-html` expects a page built by `building-exam-reference-html` to compress; `building-exam-answer-layer` edits whichever HTML page you already have; `teaching-exam-sections` needs nothing but your course documents.

> On a shared team repo instead? Copy the skill folders to `.claude/skills/` inside that repo and everyone who clones it gets them.

## The audit script

`building-exam-recap-html/audit_page.py` is shared by the three HTML skills, so the reference and answer-layer skills call it from their sibling folder. Install `building-exam-recap-html` alongside them, or copy the file next to your pages.

```bash
python3 audit_page.py topic.html                       # one page
python3 audit_page.py *.html --source booklet.txt      # also diff section numbers against the source
python3 audit_page.py page.html --no-dashes --forbid Disco,KNIME --max-line 68
```

It fails on: unbalanced or mis-nested tags (with the line number), `<details>` nesting that does not return to 0 or exceeds the limit, broken `#links`, duplicate ids, heading numbers that skip or repeat, section numbers in the source that never made it into the page, an answer-layer band count that disagrees with its long-version count, and a question that carries two bands. It warns on a reading column narrower than 1100px. Tested against six deliberately broken copies of a real 140 KB page; it caught all six.

## Requirements

- **Claude Code** (CLI, desktop, or IDE extension).
- **Python** with `python-docx`, for building the booklet and for reading it back via the mirror: `pip install python-docx`. Reading/using either skill's instructions doesn't need it; generating or re-reading the `.docx` does.

## What's inside

| File | Purpose |
|---|---|
| `building-exam-booklets/SKILL.md` | Booklet workflow, grading rules, and the Phase 6 handoff/audit discipline. |
| `building-exam-booklets/booklet-format.md` | The visual format spec, the runnable `python-docx` engine, and the verification checklist. |
| `building-exam-reference-html/SKILL.md` | HTML reference-page workflow: the section-by-section approval loop, procedural-vs-theoretical example style, page shape, and the end-of-topic audit. |
| `building-exam-reference-html/template.html` | The starting page: both themes, 1240px column, purpose index, callout taxonomy, click-to-reveal worked examples, one theoretical and one procedural section. Passes its own audit. |
| `building-exam-recap-html/SKILL.md` | Recap-layer workflow: what compresses and what must not, the spine, the fragments-plus-assembler build, and the ratio audit. |
| `building-exam-recap-html/audit_page.py` | The structural audit for **every** HTML page in the family (reference, recap, answer layer). Stdlib only, exit code 1 on failure. See below. |
| `building-exam-answer-layer/SKILL.md` | Answer-layer workflow: the exam-logistics intake, how a compact answer is derived and stamped, the trigger sheet, and the depth-2 audit. |
| `teaching-exam-sections/SKILL.md` | The method: read the folder, audit lecture depth against exam depth, the concept ladder, quick/normal/deep, the outside-material rules, the why-gate, drill tiers, marking, the log. |
| `teaching-exam-sections/method.md` | The teaching moves in detail, with question templates by rung. |
| `teaching-exam-sections/depth-audit.md` | Template for `course-map.md`, the per-section depth gap. |
| `teaching-exam-sections/learner-log.md` | Template for the persistent log the teacher reads at the start of each session. |
| `teaching-exam-sections/session-prompt.md` | The same method as a paste-in prompt for any AI chat. |
| `teaching-exam-sections/example-session.md` | A short transcript of the method on an invented course. |

## License

MIT — use it, fork it, adapt it for your own courses.
