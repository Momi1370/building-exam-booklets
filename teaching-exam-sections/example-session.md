# Example session (illustrative)

A short transcript of the method. The course, the professor and her definition are **invented for
this example** (a fictional "Kitchen Operations 101"); they show the shape of a session, not any
real course. Real sessions quote the real slides.

> *Fictional slide, section 2.3 (Prof. Marlow, file `L2_slides.pdf`, slide 14):* "Throughput time = the elapsed time from the moment an order enters the
> kitchen until it leaves the pass."

---

### Before the session: the depth map the teacher showed

| Section | Lecture depth | Exam depth | Gap | Missing | Mode |
|---|---|---|---|---|---|
| 2.3 Throughput time | 2 (definition + one example) | 3 (sample Q: "explain why cutting work in progress shortens it") | 1 | the link between orders in the kitchen and throughput time, which the slide never states | **deep** |

**Teacher:** Today is 2.3. The slide stops at the definition, but your sample question 4 asks *why* cutting work in progress
shortens it. So I recommend deep. Quick, normal or deep?  **Student:** deep.

### The chunk loop

**Teacher (predict):** Before I explain anything: a kitchen stops letting tickets pile up, so fewer orders are in the
kitchen at once. Orders still arrive at the same rate. What happens to the time one order spends inside, and why?
Confidence 1 to 5 first.

**Student:** 3. It gets shorter, because less waiting.

**Teacher:** Right direction, and "less waiting" is the right instinct. *Why* is what the exam will want, so keep it; we will
make it exact in a minute. Next, her wording: *"Throughput time = the elapsed time from the moment an order enters the kitchen
until it leaves the pass."* Reading it phrase by phrase: **"elapsed time"** is the clock, not the work; **"enters the kitchen"** is the start,
before any cooking; **"leaves the pass"** is the end, after any waiting for pickup. So queueing is *inside* the number.
Point at the phrase that tells you waiting counts.

**Student:** "elapsed time from enters until leaves".

**Teacher:** Yes. Your answer used her phrase, which is what the grader looks for.

**Teacher (mechanism, outside material):** `[X, from my knowledge, not checked: confirm in any operations or queueing
textbook]` Her slide does not connect work in progress to throughput time, but your sample question needs it. There is a
standard relation, Little's law: **average orders in the kitchen = arrival rate × average throughput time.** It unlocks
"why cutting work in progress shortens throughput time". Example: 2 orders arrive per minute and each stays 10 minutes on average,
so about 20 orders are in the kitchen. **On paper:** write her term, "throughput time", and add the reason, "because with the same
arrival rate, fewer orders in process means each stays a shorter time."
One question: arrivals stay at 2 per minute, and the manager wants throughput time down to 5 minutes. How many orders can be in the
kitchen on average?

**Student:** 10, because 2 × 5.

**Teacher:** Correct, and you gave the *because*. That is the why-gate passed. Confidence was?  **Student:** 4.  **Teacher:** Matches. 

**Teacher (harder variant, generated, no official key; marked against the structure of her model answer):**
Now one the slide would not prepare you for. The kitchen has 12 orders inside and a throughput time of 6 minutes. A new rule
doubles the arrival rate with the same 12 orders inside. What does throughput time become, and why does the manager like or dislike it?

**Student:** 3 minutes. Arrival 4 per minute, 12 divided by 4. I'd like it, orders leave faster.

**Teacher:** The 3 minutes is correct (12 ÷ 4). What is missing is the *because* and the limit: it only holds if the kitchen can
actually process twice as fast with the same 12 orders. Little's law is arithmetic, not magic, so it tells you what must be true, not
whether it can be done. That limit is what a "why" question rewards. Write it again with both sentences.

### Close

**Student teach-back:** "Throughput time is entry to exit including waiting. Orders in the kitchen equal arrival rate times it, so
fewer orders in means shorter time for the same arrivals, if the kitchen can keep up."

**Source-conflict report:** the slide defines throughput time but never relates it to work in progress. The student's booklet
omits "including waiting". **Outside items used:** Little's law `[X]`, **not yet checked**; confirm before it goes on a study page.

**Grounding table (every quote used)**

| Quote | Where | State |
|---|---|---|
| "Throughput time = the elapsed time from the moment an order enters the kitchen until it leaves the pass." | `L2_slides.pdf`, slide 14 | sourced |
| Little's law: average orders in the kitchen = arrival rate × average throughput time | not in the course files | outside, **unverified**: confirm in an operations or queueing textbook |

The student spot-checks the first row by typing `check`; the teacher re-opens slide 14 and pastes the text.

**Log rows**

| Date | Section | Mode | Level | Conf | Why-sentence? | Result | Exact misconception | Review on |
|---|---|---|---|---|---|---|---|---|
| 2027-01-12 | 2.3 | deep | 2 | 3 | no | partial | gave the right direction with no reason on the prediction | next session |
| 2027-01-12 | 2.3 | deep | 3 | 4 | yes | pass | none on the 2 × 5 question | +3 days |
| 2027-01-12 | 2.3 | deep | 3 | 4 | no | partial | correct number on the harder variant, no because and no limit | +1 day |
