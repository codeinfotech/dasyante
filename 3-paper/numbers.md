# Every number, and where it came from

Quick reference. When someone asks "where does that figure come from?", it's here.

Source key: **[P]** = paper (`paper.pdf`) · **[H]** = `../2-product/status.md` ·
**[M]** = `../1-business/market.md`

---

## Extraction accuracy

| Number | Value | What it means | Source |
|---|---|---|---|
| Type F1 (all 30 patients) | 0.855 | Did we spot the right kind of finding | P Table 3 |
| Type F1 (dev 8) | 0.901 | Same, on tuned patients | P Table 3 |
| Type F1 (unseen 20) | 0.837 | Same, out of the box | P Table 3 |
| Identity F1 | 0.751 | Type + anatomy + side all correct | P Table 3 |
| Full-frame F1 | 0.634 | **All six boxes correct at once** — the strictest measure | P Table 3 |
| Full-frame, dev 8 | 0.745 | | P Table 3 |
| Full-frame, unseen 20 | 0.593 | The real generalisation cost | P Table 3 |

**Per-slot accuracy (dev 8):** assertion 0.956 · anatomy 0.953 · laterality 0.953 ·
measurement 0.950 · temporal change 1.000 **[P §5.2]**

**Why full-frame is so much lower than per-slot:** six slots must all be right
simultaneously. Small error rates multiply. This is a punishing metric and we report it
anyway.

## Baselines — what the pipeline is worth

| System | Full-frame F1 | Source |
|---|---|---|
| **FindingFrame (GPT-5)** | **0.634** | P Table 3 |
| GPT-4o + our pipeline | 0.593 | P Table 3 |
| BioClinical ModernBERT-large (fine-tuned) | 0.296 | P Table 3 |
| Regex | 0.169 | P Table 3 |
| GPT-5 zero-shot | 0.144 | P Table 3 |
| GPT-4o zero-shot | 0.088 | P Table 3 |

All improvements significant at p < 0.001 (McNemar). **GPT-5 goes from 0.144 to 0.634 with
no model change** — that delta is the entire product.

## Hallucination — the core claim

| System | Hallucination | Accuracy | Source |
|---|---|---|---|
| **FindingFrame** | **0.000** | 0.649 | P Table 8 |
| GPT-5 over raw reports | 0.861 | 0.262 | P Table 8 |
| GPT-4o over raw reports | 0.784 | 0.382 | P Table 8 |

208 frozen questions. Evidence grounding 0.952. Free-form extraction produced 2.6× more
findings but only **20.7%** were evidence-valid **[P §6.1]**.

## Tracking — the weak spot

| Number | Value | Source |
|---|---|---|
| Strict Jaccard track F1 | **0.338** | P §5.8 |
| Same, product-reported | 0.382 | H §9 |
| Track purity / coverage | 0.580 / 0.525 | P §5.8 |
| Split rate / merge rate | 0.157 / 0.034 | P §5.8 |
| Latest-status accuracy | 0.895 | P §5.8 |

**Splits by cause:** anatomy granularity **50.0%** (64 of 128) · multi-slot 25.8% ·
laterality 13.3% · other 10.9% **[P §5.8]**

Half of all tracking errors have one fixable cause.

## Domain transfer

| Target | Result | Source |
|---|---|---|
| Echocardiography | macro-F1 0.893, 3,910 frames, 1,563 tracks, 50 patients | P Table 9 |
| Cost of that port | 45 lines of config, 0 code changes | P §5.6 |
| RadGraph2 (independent expert gold) | Type F1 0.737 | P Table 10 |
| Chest ImaGenome (independent expert gold) | Type F1 0.782 | P Table 10 |
| Evidence anchoring on external gold | 0.963–0.966 | P Table 10 |
| Cross-exam change direction | 0.814 | P Table 10 |

## Cost

| Number | Value | Source |
|---|---|---|
| Per report (GPT-5, 1 call) | **$0.0144** | P Table 12 |
| Per report (DeepSeek-V4-Pro, live) | ~$0.014 | H |
| Latency per report | 36.9s | P Table 12 |
| 300-report benchmark | $4.32 | P appendix |
| Entire research project | $9.78 | P appendix |
| Model spread (5 backends) | Type-F1 range 0.027 | P |

## The product

| Number | Value | Source |
|---|---|---|
| Backend tests | **69 pass / 14 skip** | Verified in this repo, 2026-08-22 |
| Gate-failed (quarantined) rate | 8% | H §5 |
| Endpoints / routers / services | 24+ / 11 / 16 | H §2 |
| Web routes | 13 | H §2 |
| DB tables / migrations | 24 / 7 | H §2 |
| Demo patient RECIST flip | naive PD → confirmed PR (−38.9%) | H §1 |

**Synthetic κ shown in-app** (NOT real, banner-labelled): finding type 0.85 · anatomy 0.93 ·
laterality 0.74 · assertion 0.79 · temporal change **−0.09** · full-frame 0.44 **[H §5]**

Temporal change below zero means worse than random. It is the clearest single argument for
why a human gate exists.

## Market

| Number | Value | Source |
|---|---|---|
| Oncology RWE market | $974M (2026) → $3.09B (2036) | M |
| TAM | $4–6B (software-only ~$1.7B) | M |
| SAM | ~$1.1B | M |
| Target ARR, year 5 | $6–12M | M |
| Manual chart abstraction | ~1 hour of specialist time | M |
| Our price / their price per patient | $500–1,000 / $1,500–3,000 | M |
| National Cancer Grid | 244–380+ centres, ~860,000 patients/yr | M |
| Tata Memorial | 43,000–70,000 new patients/yr | M |
| Flatiron exit | $1.9B (2018), reportedly $10–15B (2026) | M |

---

## Numbers to be careful with

- **Track F1 appears as both 0.338 and 0.382.** Different scoring runs (paper cohort vs
  product-reported). Say "0.34–0.38" and be ready to explain both.
- **Full-frame 0.634 is not "63% accurate."** It means all six fields correct at once.
- **0% hallucination is not 0% error.** See `../1-business/what-we-can-say.md`.
- **The κ figures are synthetic.** Never present them as real.
