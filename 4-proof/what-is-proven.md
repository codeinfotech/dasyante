# What is proven

The evidence ledger. Every line here is defensible with an artefact behind it. If a claim is
not on this list, we do not make it — see `../1-business/what-we-can-say.md`.

**Last updated:** 2026-08-22

---

## 1. The architecture works as designed

| Claim | Number | Evidence |
|---|---|---|
| Finding-type accuracy, 30 patients | macro-F1 **0.855** | Paper Table 3 |
| Identity accuracy (type+anatomy+side) | F1 **0.751** | Paper Table 3 |
| Full-frame (all six slots at once) | F1 **0.634** | Paper Table 3 |
| Per-slot accuracy, dev cohort | **0.950 – 1.000** | Paper §5.2 |
| Beats every baseline | all **p < 0.001** | McNemar tests vs regex, GPT-4o, GPT-5 zero-shot |

For scale: raw GPT-5 zero-shot on the same reports scores **0.144** full-frame. The pipeline
is doing the work, not the model.

## 2. The evidence gate does what we say

| Claim | Number | Evidence |
|---|---|---|
| Hallucination rate on 208-question longitudinal QA | **0.000** | Paper Table 8 |
| Same benchmark, GPT-5 over raw reports | **0.861** | Paper Table 8 |
| Same benchmark, GPT-4o over raw reports | **0.784** | Paper Table 8 |
| Evidence grounding rate | **0.952** | Paper Table 8 |
| Free-form extraction produced 2.6× more frames — but only | **20.7% evidence-valid** | Paper §6.1 |

This is the core claim and it is the best-supported one in the repo.

## 3. It transfers to new domains without retraining

| Domain | Result | Evidence |
|---|---|---|
| Echocardiography | 3,910 frames, 1,563 tracks, macro-F1 **0.893**, zero pipeline failures | Paper §5.6, Table 9 |
| Cost of that transfer | **45 lines** of taxonomy config, zero changes to 1,200+ lines of pipeline code | Paper §5.6 |
| Chest X-ray, RadGraph2 (expert-annotated, independent) | Type F1 **0.737** | Paper Table 10 |
| Chest X-ray, Chest ImaGenome (expert-annotated, independent) | Type F1 **0.782** | Paper Table 10 |
| Evidence anchoring on *independent* expert gold | **96.3–96.6%** | Paper Table 10 |
| Cross-exam change direction, ImaGenome | **0.814** | Paper Table 10 |

The chest X-ray results matter more than the rest: that gold was annotated by other people,
not us.

## 4. It is model-agnostic

Works across GPT-5, GPT-4o, DeepSeek-V4-Pro, GLM-5.2 and MiniMax-M3 with no retraining.
Type-F1 spread across backends: **0.027**. Running in production on DeepSeek-V4-Pro at
**~$0.014/report**.

No vendor lock-in, on-prem deployable, and a hedge as model prices fall.

## 5. The software is built and running

| Claim | Evidence |
|---|---|
| 69 backend tests pass (14 skip, all need a live DB) | Verified 2026-08-22 in this repo |
| Web build clean | `tsc` + `next build` green |
| 24+ endpoints, 11 routers, 16 services | `2-product/api/` |
| 13 web routes | `2-product/website/app/` |
| 24 tables, 7 migrations, row-level security, append-only triggers | `2-product/database/` |
| Deployed and reachable | `2-product/status.md` §5 |

## 6. The audit trail is real and independently checkable

| Claim | Evidence |
|---|---|
| Hash chains recompute from scratch, exit 0/1 | `verify_chain.py` → **OVERALL PASS** |
| Tampering is caught | Negative control in the same script |
| Append-only enforced in the database, not the app | Postgres triggers that fire even for the app role; `ff_app` has no UPDATE/DELETE/TRUNCATE grant |
| Full write path works end to end | link-confirm → review → target lesion → RECIST → sign-off → audit packet (JSON/CSV/PDF) |
| RECIST computed **only** over human-confirmed tracks | By design — a false split cannot fabricate a progression call |

## 7. The money moment is real

On `DEMO-NSCLC-01` (synthetic, safe to show anyone): naive linking splits one shrinking
liver metastasis and calls it a new lesion → **Progressive Disease**. One human track-merge
recomputes over the confirmed target → **Partial Response, −38.9%**.

Same data. Opposite treatment decision. Fully attributed and signed.

## 8. Unit economics are measured, not estimated

$0.0144/report (paper Table 12). $4.32 for the full 300-report benchmark. $9.78 total LLM
spend for the entire research project.

---

## What this adds up to

We can defend: **an architecture that provably cannot invent facts, that transfers across
clinical domains and model vendors without retraining, wrapped in deployed software with a
database-enforced audit trail that an outsider can re-verify.**

We cannot yet defend that a doctor agrees with it. That is
**[what-is-not-proven.md](what-is-not-proven.md)**, and it is the only thing standing between
this and revenue.
