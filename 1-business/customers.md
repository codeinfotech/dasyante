# Customers

Who buys, who validates, and where each one stands. **Keep the status column current — this
file is the pipeline.**

---

## The split that matters

**India validates. Pharma pays.**

Indian hospitals will not fund this — their software budgets are $10–30K/year. What they
give us is something money can't buy quickly: clinical validation, huge patient volume, and
a multilingual oncology dataset no US competitor can reach.

The dollars come from pharma and CROs running trials, billed in USD.

Confusing these two is the fastest way to build the wrong company.

---

## Group 1 — Validation partners (India)

| Who | Size | Why them | Status |
|---|---|---|---|
| **Tata Memorial Centre** | 43,000–70,000 new patients/yr | The anchor. One flagship site unlocks the whole Grid. | **Not started — need one contact** |
| **National Cancer Grid** | 244–380+ centres, ~860,000 new patients/yr = 60–70% of all Indian cancer | Distribution + the data asset | Not started, gated on TMC |

**What we want from them:** a 200-patient clinician-adjudicated validation, then two registry
deployments.

**What they get:** a reviewer accelerator that cuts chart abstraction from ~1 hour to ~20
minutes, fully source-traceable, free during validation.

**The blocker is not technical.** The study apparatus is built and deployed — blinded
two-reader task, per-slot Cohen's κ, review UI, the lot. This is now a people problem: we
need one introduction.

---

## Group 2 — Payers (global pharma / CRO)

| Who | Why them | Status |
|---|---|---|
| CROs running oncology trials in India | India CRO market $6.74B (2025) → $12B (2035) | Not started |
| Pharma sponsors needing RECIST central review | They pay $1.5–3K/patient today | Not started |
| Pharma RWE teams | Buyers for the licensed dataset, year 3+ | Not started |

**The pitch to them:** audit-grade abstraction and RECIST pre-reads at $500–1,000/patient,
50–70% below manual central review, with per-fact provenance that survives an FDA
submission.

**What unlocks the first call:** one number — *"X% of automated reads flip RECIST category
after confirmed tracking."* We have the machinery to produce it and have not run it yet.

---

## Why now (use this, it's real)

- **FDA and EMA** published joint guiding principles for AI in drug development, Jan 2026 —
  they now want documented provenance for every data element.
- **India's CDSCO** is tightening AI medical-device rules.
- A 2025 **HHS rule** requires AI tools to sit inside formal risk analysis.
- **Over 70% of healthcare organisations** say governance, not features, is what gates
  purchase. Procurement is a compliance conversation now.
- **80%+ of physicians** use AI professionally (2026 AMA survey). The market is warm.

The line: *"the 2026 rules require exactly what we architected in 2024."*

---

## Who we do NOT sell to

**Ambient scribes / clinical documentation.** Do not enter. Do not get compared.

That market is $1.2B → $15B and it is the most crowded, best-funded category in healthcare
AI — 44% of all deal activity and 60% of the dollars. Abridge alone has raised $700M+ at a
$5.3B valuation with $100M+ ARR. A new entrant cannot win there.

If someone puts us in that box, correct it immediately:

> *"Scribes produce notes for humans. We produce audited data for regulators."*

**"Be the backbone of hospital data."** Also no. In India, ABDM *is* the backbone — it is
government-owned with a billion linked records. Plug into it, never rebuild it.

---

## Next actions

1. Find one Tata Memorial or NCG contact. **This is the single highest-value action in the
   company.** Everything else is gated on it.
2. Run the 200-patient validation.
3. Produce the RECIST-flip concordance number.
4. Take that number to two CROs.

See `6-next/plan.md`.
