# What to do next

**Stop building. Start converting.**

The platform is past the point where new features raise the value of the company. Evidence
raises it now. Everything below is ordered by how much it unlocks.

**Last updated:** 2026-08-22

---

## 1. Run a real two-reader doctor study — *everything is gated on this*

**~30 reports, two board-certified radiologists, blinded.**

The apparatus is finished and deployed: stratified 200-frame sample, blinded double-read,
per-slot Cohen's κ with bootstrap confidence intervals, review UI live, protocol written up
in `../4-proof/doctor-study.md`.

**This is not an engineering task any more. It is one introduction at Tata Memorial or the
National Cancer Grid.**

What it unlocks, all at once:
- The seed round slide — real κ replaces the synthetic banner.
- The NCG letter-of-intent conversation.
- The paper's #1 blocker (it cannot publish without this).
- The right to describe the system as clinically validated.

Target: **κ ≥ 0.8** on frame-level and track-level judgments.

> Nothing else on this list is worth starting before this one is in motion.

## 2. Produce one killer number

> *"X% of automated reads flip RECIST category after confirmed tracking."*

We have the machinery, the demo patient, and the RECIST engine. Nobody has run it across the
cohort and written down the number.

This is the pharma/CRO wedge in a single sentence. It says: *if you use unconfirmed AI
tracking, X% of your response calls are wrong.* That is a number a trial sponsor cannot
ignore.

Pair it with the ROI line: **~1 hour → ~20 minutes per patient, 100% source-traceable.**

## 3. Use the audit packet as the leave-behind

After every meeting, send the PDF audit packet. It is the only artefact in this space that
lets someone verify our claims without trusting us — they can run `verify_chain.py`
themselves.

Most competitors send a deck. We can send a re-verifiable record.

## 4. Two paid pharma/CRO pilots

Priced per patient ($500–1,000). Only after steps 1 and 2 — without real κ and the flip
number, there is nothing to sell.

---

## Engineering, only when it blocks the above

Ranked. Do not do these instead of steps 1–4.

| Task | Why | Blocking? |
|---|---|---|
| Swap MIMIC text for synthetic on the public URL | Removes the screen-share-only restriction; lets us send a live link | Yes, for remote demos |
| Anatomy granularity in the linker | Fixes exactly 50% of all track splits — the single largest quality win available | No, but it's the cheapest real improvement |
| Raise throughput above ~5 calls/min | Needed for any real backfill | Only at pilot scale |
| Rehearse a backup restore + re-verify | Diligence will ask. "PITR exists" is not an answer | Asked at diligence |
| Lobe-aware pneumonia linking | Known false-merge source | No |

## Explicitly parked — do not build

Voice/Sarvam transcription · text-to-speech and translation · general handwriting OCR ·
department-merge · discharge summaries · multi-tenant onboarding UI · SSO · DICOM/EHR.

Each is a separate company, and the speech pieces are Sarvam's business, not ours. The old
implementations are preserved in `../9-old/cliniq/` if any of it is ever worth mining.

---

## The one-sentence version

> The software is done enough. Get one doctor to check it, count how often confirmed tracking
> changes the answer, and take that number to pharma.
