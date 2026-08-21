# Dasyante

**We turn a cancer patient's radiology reports into data a regulator will accept.**

An LLM reads each report and pulls out structured facts. Every fact must quote the exact
sentence it came from, or it gets thrown out. Plain code — not the model — decides which
findings are the same lesion over time, and computes RECIST 1.1 tumour response. A doctor
confirms every track and signs off. Every fact and every signature is hash-chained, so
anyone can re-check the whole record from scratch.

The product name is **Dasyante**. The technology is **FindingFrame**. The company is
**IndigoEdge**.

---

## Why this exists

Turning cancer scans into trial-grade data costs about **one hour of specialist time per
chart**. Drug trials also pay for Blind Independent Central Review — two radiologists plus
a tiebreaker — to decide if a tumour grew. Normal AI can't replace this, because pharma and
regulators reject data they cannot trace back to a source.

So the problem isn't accuracy. It's **admissibility**. We built for admissibility first.

## The one idea

> The model reads language. Plain code owns identity, linking and scoring.

An LLM that names things freely will call the same tumour "liver met", "hepatic
metastasis", and "innumerable hepatic lesions" across three reports, and nothing downstream
can tell they're the same thing. So we don't let it name anything. It fills six fixed slots,
and a deterministic key — `finding type | anatomy | side` — decides identity. Same reports
in, same answer out, every single time.

## Where to start

New here? Read **[start-here.md](start-here.md)**. It tells you which four files to read and
in what order, depending on whether you're an investor, an engineer, or a doctor.

## What's in here

| Folder | What it holds |
|---|---|
| **[1-business/](1-business/)** | Why this is a company: pitch, market, pricing, customers, competitors |
| **[2-product/](2-product/)** | The working software — API, worker, website, database, engine |
| **[3-paper/](3-paper/)** | The research paper and its numbers in plain words |
| **[4-proof/](4-proof/)** | What we have actually proven, and what we have not |
| **[5-run-it/](5-run-it/)** | How to start it locally and how to deploy it |
| **[6-next/](6-next/)** | What to do next, and why |
| **[9-old/](9-old/)** | The earlier ClinIQ platform, parked. Kept, not deleted. |

## Honest status

The software is **built, deployed and working**. 69 backend tests pass. A doctor can log in
today, review a patient, merge a track, and download a signed audit packet.

What is **not** done: no real doctor has validated it yet. The agreement scores shown in the
app are synthetic and labelled as such. Until a real two-reader study runs, this is a
**reviewer accelerator with a human gate** — not an autonomous system. Read
**[4-proof/what-is-not-proven.md](4-proof/what-is-not-proven.md)** before making any claim
to anyone outside the team.

---

*Derived from the `pre` monorepo (`Sher110106/pre` @ `f7a196f`), reorganised business-first.
The original is unchanged. See [start-here.md](start-here.md#where-this-came-from).*
