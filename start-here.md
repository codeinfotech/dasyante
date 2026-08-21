# Start here

Four files, in order, depending on who you are. Don't read the whole repo.

---

## If you are an investor

1. **[1-business/pitch.md](1-business/pitch.md)** — one page. The whole thesis.
2. **[4-proof/what-is-proven.md](4-proof/what-is-proven.md)** — what we can defend.
3. **[4-proof/what-is-not-proven.md](4-proof/what-is-not-proven.md)** — what we can't. Read this
   one properly. It is the honest version of the gap, and it is short on purpose.
4. **[1-business/money.md](1-business/money.md)** — pricing, costs, and how revenue arrives.

Then, if you want depth: **[1-business/market.md](1-business/market.md)** for sizing and
**[1-business/competitors.md](1-business/competitors.md)** for who else is here.

## If you are an engineer

1. **[2-product/what-it-does.md](2-product/what-it-does.md)** — product overview and quickstart.
2. **[2-product/status.md](2-product/status.md)** — what was built, what's deployed, what's missing.
3. **[5-run-it/how-to-start.md](5-run-it/how-to-start.md)** — get it running locally.
4. **[2-product/spec.md](2-product/spec.md)** — the build spec, when you need the detail.

Code lives in `2-product/api` (FastAPI), `2-product/worker`, `2-product/website` (Next.js),
`2-product/engine` (the vendored FindingFrame engine), `2-product/database` (SQL migrations).

## If you are a doctor or a clinical partner

1. **[3-paper/in-plain-words.md](3-paper/in-plain-words.md)** — what the system does, no jargon.
2. **[4-proof/demo.md](4-proof/demo.md)** — the five-minute demo, including the case where
   naive tracking says the cancer grew and confirmed tracking says it shrank.
3. **[4-proof/doctor-study.md](4-proof/doctor-study.md)** — the two-reader agreement study we
   want you to help us run.
4. **[3-paper/paper.pdf](3-paper/paper.pdf)** — the full research paper.

## If you are new to the team

Read the investor list, then the engineer list. Then
**[6-next/plan.md](6-next/plan.md)** to see what's actually being worked on.

---

## The 30-second version

Cancer patients pile up 20–40 scans over years. Someone has to read all of them and work out
which lumps are new, growing, or gone. That takes about an hour per patient, and drug trials
pay two radiologists plus a tiebreaker to do it.

AI can read the reports. But pharma and regulators won't accept AI output they can't trace,
so nobody can actually use it.

We made every single fact quote its source sentence, and we made plain code — not the AI —
decide which lump is which. That makes the output checkable. A doctor confirms and signs.
Everything is hash-chained so an outsider can re-verify it.

We validate in India (cheap, huge patient volume, Tata Memorial and the National Cancer Grid).
We sell to global pharma and CROs in dollars.

---

## Where this came from

This repo is a reorganised copy of the `pre` monorepo — `Sher110106/pre` at commit `f7a196f`
— restructured so the business logic reads first and the code reads second. Folder and file
names were changed to plain words. **Nothing was deleted.** The original repo is untouched.

What moved where:

| Was | Is now |
|---|---|
| `strategy/` | `1-business/` |
| `findingframe/backend/` | `2-product/api/` |
| `findingframe/worker/` | `2-product/worker/` |
| `findingframe/web/` | `2-product/website/` |
| `findingframe/infra/engine_vendor/` | `2-product/engine/` |
| `findingframe/infra/supabase/migrations/` | `2-product/database/` |
| `findingframe/infra/docker` + `scripts` | `2-product/setup/` |
| `findingframe/docs/` | split across `2-product/`, `4-proof/`, `5-run-it/` |
| `archive/cliniq-era/` | `9-old/cliniq/` |

Two things changed in the code, both to make this repo stand alone:

- `engine_path` now defaults to the vendored engine at `2-product/engine` instead of an
  external `tmc/` checkout that isn't in this repo. This is why the engine tests pass here.
- Path constants renamed to match the new folders (`BACKEND_DIR` → `API_DIR`, and so on),
  plus the matching Dockerfile and compose path updates.

Verified after the move: **69 backend tests pass, 14 skip** (the skips all need a live
database connection) — the same result the original reports.

The research engine, the marketing site, and the older `Med copy` checkout are separate
repos and are **not** here. `2-product/engine/` is a vendored, pinned copy of the engine
(see `2-product/engine/VENDOR_SHA`), which is all the product needs to run.
