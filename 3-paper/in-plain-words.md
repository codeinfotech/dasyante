# The paper, in plain words

The full paper is `paper.pdf`. This is what it says without the jargon.

---

## The problem

A cancer patient has 20–40 scans over 3–5 years. Each one produces a written report. To know
whether the cancer is growing, someone has to read all of them in order and work out which
lump in report 14 is the same lump from report 1.

That takes hours per patient. It is a known cause of doctor burnout, and missed trends cause
real mistakes — treatment decisions turn on whether a tumour is stable or growing.

Existing AI reads **one report at a time**. None of it connects findings across reports.

## Why you can't just ask an AI

Ask a language model to list findings and it names them however it feels like. The same
tumour becomes:

- "hepatic metastases"
- "liver mets"
- "multiple hepatic lesions"
- "innumerable hepatic metastases"

Four names, one tumour. Now try to work out automatically whether it grew. You can't — the
identity is unstable because it depends on the model's phrasing that day.

Worse, the model will confidently state things the report never said. On the paper's own
test, plain GPT-5 reading raw reports **made things up 86% of the time**.

## The fix, in one sentence

> Don't let the AI name anything, and don't let it decide what matches what.

## How it actually works

Five steps:

1. **Clean** — strip boilerplate, split the report into sections. Plain code.
2. **Extract** — the AI fills six fixed boxes for each finding, choosing from fixed lists:
   - what it is (from 20 allowed types) · present/absent/uncertain · where · which side ·
     size · did it change
   
   Plus one thing that is not optional: **the exact sentence it came from**.
3. **Check the quote** — plain code searches the original report for that sentence. Not
   there word-for-word? The finding is flagged and quarantined. No exceptions.
4. **Link** — plain code, no AI, builds a key: `finding type | anatomy | side`. Same key
   means same lesion. Same reports in, same answer out, every time.
5. **Summarise** — group everything into NEW, WORSENED, STABLE, RESOLVED, IMPROVED,
   RECURRENT — each with its source sentences attached.

The whole trick is step 2 and step 4. The AI does the one thing it's good at (reading
English). Plain code does the things that must be reproducible (deciding identity, checking
quotes, doing maths).

## What they found

**It works.** 0.855 on identifying finding types across 30 patients. 0.95–1.00 accuracy on
the individual boxes. Plain GPT-5 with no pipeline scores 0.144 on the strictest measure —
the pipeline is doing the work, not the model.

**It cannot make things up.** 0% hallucination on a 208-question test, versus 78–86% for
plain GPT. That isn't a better model, it's the quote-check. A fact with no real source
sentence never gets in.

**It moves to new domains almost free.** They pointed it at heart ultrasound reports by
swapping **45 lines** of configuration — no code changes to 1,200+ lines of pipeline —
and got 0.893. They pointed it at chest X-rays graded against *other people's* expert
annotations and got 0.74–0.78, with 96% of quotes verifying.

**It doesn't care which AI you use.** GPT-5, GPT-4o, DeepSeek, GLM, MiniMax — the spread
between them is 0.027.

**It's cheap.** 1.4 cents per report. The entire research project cost $9.78 in AI calls.

## What they admit doesn't work yet

**Linking lumps across time is the weak part — 0.34.** The main reason is boring and fixable:
one report says "lung", the next says "right lower lobe lung", and the key no longer matches.
That single cause is exactly **50%** of all the errors.

**No doctor has checked it.** The gold-standard answers were written by the engineers. The
two-radiologist agreement study is designed, built and ready — it has not been run. The
paper is explicit that this is required before any clinical claim.

**Small and narrow.** 30 patients, hand-picked, English only, one hospital system.

## Why the weakness is the product

If linking is only 0.34, you cannot let the machine decide alone. So it doesn't — **a doctor
confirms every track before anything is computed.**

That's not a workaround. It's the design. And it's why the demo is what it is: naive linking
splits a shrinking tumour in two and reports the cancer is **growing**. A doctor merges them
in one click and the true answer appears — the tumour **shrank 38.9%**.

Opposite treatment decision, same data. That gap is the reason a human is in the loop, and
it's the reason the product exists.
