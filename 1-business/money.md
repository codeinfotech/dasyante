# Money

How this makes money, what it costs to run, and what a deal is worth.

> Numbers here come from `market.md`, `product-and-market.md`, the paper (`3-paper/`), and
> measured engine cost. Where a figure is our estimate rather than an analyst's, it says so.

---

## What it costs us to run

Measured, not guessed.

| Item | Cost | Source |
|---|---|---|
| One report through the engine | **$0.0144** | Paper Table 12, GPT-5, 1 call/report |
| One report on DeepSeek-V4-Pro | **~$0.014** | Live in production |
| Full 300-report benchmark | **$4.32** | Paper appendix |
| Whole research project, all LLM spend | **$9.78** | Paper appendix |

A patient is roughly 10–40 reports. So **the AI cost of a full patient is about 15–60 cents.**

The real cost is the doctor's review time, not the model. That is the whole point of the
business: we are selling clinician time saved, and Indian clinician time is 5–10× cheaper
than US abstraction shops for the same audit-grade output.

**Cost falls over time.** Model prices keep dropping and we are model-agnostic — four
backends, no retraining, swappable by config. We do not have to renegotiate anything to
take the saving.

**Current throughput cap: ~5 LLM calls/minute.** Fine for pilots. Not enough for a
10,000-report backfill. Raising this is an engineering task, not a research one.

---

## How we charge

Three lines. They are not equally important.

### 1. Pharma / CRO trial work — **this is the business**

Sell AI-assisted, clinician-approved abstraction plus a RECIST pre-read.

- **Our price: $500–1,000 per patient**
- **What they pay today: $1,500–3,000 per patient** for manual central review
- **They save 50–70%.** We keep a very large margin, because our cost is ~$0.50 of compute
  plus Indian clinician review time.

Year 5 target: 10–15 trials × 250–400 patients each = **$2.5–6M/year**.

Billed in USD. This is the only line that makes the company work.

### 2. National Cancer Grid registry deployments — **validation, not riches**

- ~60 centres of 244–380 × ~$25K/centre/year ≈ **$1.5M ARR**
- Indian hospital software contracts run $10–30K/year. That is not a business on its own.

Do this anyway. It buys clinical validation, distribution across the Grid, and access to
860,000 patients a year of provenance-complete data. **Do not pitch this as the revenue.**

### 3. Data licensing — **the option, from year 3**

- 50–100K curated, fully-traceable records
- 2–4 pharma deals at $250K–1M → **$1–3M/year**

This is the Flatiron move. Flatiron sold to Roche for $1.9B on the strength of curated
oncology data; Roche is reportedly weighing a sale at $10–15B. The dataset is what re-rates
the company beyond services multiples.

---

## The totals

| | Year 5 |
|---|---|
| Pharma / CRO | $2.5–6M |
| Registry | ~$1.5M |
| Licensing | $1–3M |
| **Total** | **$6–12M ARR** |

That is 0.6–1.1% of a ~$1.1B serviceable market. Deliberately unambitious. Anything above
2% top-down at this stage is fiction, and a serious investor will know it.

At oncology-data multiples (8–15× revenue with a provenance moat), that is a **$60–150M
trajectory at Series B**.

---

## Market size, short version

- **Anchor on this:** oncology RWE solutions, **$974M (2026) → $3.09B (2036)**.
- **TAM** (all oncology abstraction / RWE): **$4–6B**. Note that most of that is spend pools
  we substitute into, not software markets. Pure software TAM is ~$1.7B.
- **SAM** (audit-grade oncology abstraction + RECIST, pharma/CRO/registries): **~$1.1B**.

**Never pitch the broad "$20B RWE market" number.** Analyst scope for that ranges $2.8B to
$24.6B — a 9× spread — and it includes consulting and claims analytics we do not touch.
Quoting the small, specific number signals you have done the work. Quoting the big one
signals the opposite.

---

## What has to be true

The model above depends on one thing that has not happened yet: **a real clinician
agreement study.** Without it there is no pharma pilot, no NCG letter of intent, and no
credible price per patient.

Everything in this file is a forecast resting on `6-next/plan.md` step 1.
