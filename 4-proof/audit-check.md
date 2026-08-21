# The audit check

How an outsider verifies our claims without trusting us. This is the most commercially
valuable thing in the repo — most competitors can send a deck; we can send a record that
re-verifies itself.

---

## What is guaranteed

**Every fact traces to a sentence.** Finding → evidence text → source report → report date.
If a doctor asks *"why does this say the liver metastases got worse?"*, the chain answers
without anyone re-reading ten reports.

**Nothing can be edited after the fact.** Append-only is enforced by Postgres triggers that
fire even for the application's own role, and the `ff_app` role has no UPDATE, DELETE or
TRUNCATE grant on signed or clinical tables. Re-extraction creates a **new run** — never an
edit.

**Every run records how to reproduce it.** Engine git SHA, model ID, prompt version, schema
version, temperature, input report hashes, and a manifest hash over all of it.

**Sign-offs are hash-chained.** Computed in the database, genesis-defined, race-safe. Each
entry commits to the one before it, so removing or altering any link breaks every link after.

**RECIST is computed only over human-confirmed tracks.** A false split cannot fabricate a
progression call — structurally, not by policy.

**Facts that fail the gate are quarantined**, never silently included and never silently
dropped. Currently about **8%** of extracted facts. Lead with that number.

---

## Running the check

```bash
python 2-product/setup/scripts/verify_chain.py
```

It walks every chain, recomputes every hash from the underlying rows, and exits `0` (pass)
or `1` (fail). It does not trust any stored hash — it recomputes them all.

It ships with a **negative control**: a deliberately tampered record that the checker must
catch. A verifier that never fails proves nothing, so we prove it can fail.

Last run: **OVERALL PASS** (sign-offs and audit chains both recompute).

## In a demo

Run it live, in front of them, after signing off. Then hand over the PDF audit packet.

The point lands better than any slide: *you don't have to believe us — here is the tool that
checks us, and here is it catching a forged record.*

---

## Data protection

- Patient identifiers live in a separate, deletable vault (`patient_identifiers`); clinical
  artefacts are pseudonymised. This is the DPDP posture — India's data-protection regime.
- Crypto-shredding of free text is documented as a future step, not built.
- Secrets live only in `api/.env` and `website/.env.local`, both gitignored. No secret has
  ever been committed to this repo.

## Honest limits

- Backup and disaster recovery: Supabase point-in-time restore exists, but a **rehearsed
  restore-and-re-verify drill has never been run.** Diligence will ask. Do not claim more.
- The chain proves nobody altered the record. It does not prove the extraction was clinically
  correct — that is `doctor-study.md`, and it has not run.
