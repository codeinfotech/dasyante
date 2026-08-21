# What is not proven

The honest gap. Short on purpose.

Anyone doing serious diligence will find every item on this list. Far better that they hear
it from us first — and in this business, being the one who volunteers the weakness *is* the
sales pitch.

**Last updated:** 2026-08-22

---

## 1. No doctor has validated this — the big one

**No clinician has adjudicated a single frame.**

- All gold is engineering-curated, tagged `engineering_curated_not_clinician_adjudicated`.
- Inter-rater agreement with a board-certified radiologist has **never been measured**.
- The κ scores displayed in the product — finding type 0.85, anatomy 0.93, laterality 0.74,
  assertion 0.79, temporal change −0.09, full-frame 0.44 — are **synthetic demonstration
  data**, banner-labelled as such in the app. They prove the machinery works. They prove
  nothing clinical.

The study is fully built: blinded two-reader task, stratified 200-frame sample, per-slot
Cohen's κ with bootstrap confidence intervals, review UI deployed, protocol written
(`doctor-study.md`).

**This is no longer an engineering problem. It is one introduction at Tata Memorial.**

It is simultaneously the paper's #1 blocker and the company's #1 fundability unlock. One
body of work fixes both.

## 2. Track linking is the weak part

| Metric | Value |
|---|---|
| Strict Jaccard track F1, 30 patients | **0.338** (paper) / 0.382 (product, all 30) |
| Track purity | 0.580 |
| Coverage | 0.525 |
| Split rate | 0.157 (over-splitting is the dominant failure) |

Half of all splits (exactly 50.0%, 64 of 128) come from one cause: **anatomy granularity
drift** — "lung" in one report, "right lower lobe lung" in the next.

We publish this rather than bury it, and it is *why* human confirmation is the product. But
be clear: this is the number that blocks any autonomous claim.

## 3. Small, hand-picked cohort

- 30 radiology patients / 300 reports. 50 echo patients.
- **Not randomly sampled** — selected for oncology relevance and report volume.
- English only, single US hospital system (MIMIC-IV).
- No cross-institution testing. External validation drop is the known #1 failure mode for
  LLM radiology extraction, and we have not tested against it.
- The chest X-ray external validation is real, but both datasets are MIMIC-CXR-derived — so
  it demonstrates architecture generality, **not** cross-institution generalisation, and
  **not** external oncology validation.

## 4. Known weak spots in the numbers

- **Full-frame F1 drops 0.745 → 0.593** from development to unseen patients. That is the
  real out-of-the-box cost.
- **Strict identity F1 on external gold is low** (0.20 RadGraph2, 0.21 ImaGenome) — mostly
  because the reference annotations under-specify anatomy and laterality (42% of RadGraph2
  gold is `anatomy=unknown`, 81% `laterality=unknown`). Relaxing the key raises it to 0.61.
  We report the strict figure as a lower bound.
- **Two echo finding types score 0.000 F1** (diastolic function, wall motion abnormality).
- **Ejection fraction parses only 60.7%** of the time — because echo reports state EF
  qualitatively. No extractor can produce a number the source text doesn't contain, but it
  does mean ~40% of EF reports yield no structured value.
- **Temporal change is the most error-prone slot** (14.1% mismatch, and −0.09 κ in the
  synthetic study — below chance).
- **All tested models over-extract** catch-all findings: 27–37% of predictions vs 6.4–7.3%
  of gold.

## 5. Operational gaps

- **Throughput capped at ~5 LLM calls/minute.** Fine for pilots. Not a 10,000-report backfill.
- Single organisation. No SSO, no CI/CD, no DICOM/EHR integration, no crypto-shredding.
  All deferred deliberately.
- Backup/disaster recovery: Supabase point-in-time restore exists, but a rehearsed restore
  and re-verify drill has never been run.
- MIMIC text on the public URL means **screen-share demos only** until it is swapped for
  synthetic — the PhysioNet DUA does not cover handing raw text to non-credentialed people
  via a circulating link.

## 6. Never compared against a fine-tuned model on our own gold

Every result is zero-shot. A DeBERTa-style slot classifier trained on our 1,969 engineering
gold frames might beat it on in-distribution patients. We have not checked.

(We *did* compare against supervised baselines on the held-out cohort — BioClinical
ModernBERT-large got 0.296 full-frame vs our 0.605 — but that is trained on small data, and
it is not the same as fine-tuning on a full adjudicated corpus.)

---

## What this means

The system is **architecturally validated and engineering-validated**. It is
**not clinically validated**.

Correct description, every time:

> *A reviewer accelerator with a human gate — not an autonomous reader.*

Everything in `../1-business/money.md` is a forecast resting on closing gap #1.
