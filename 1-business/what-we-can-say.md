# What we can say

The claim boundary. **Read this before any pitch, demo, deck, email or website copy.**

One overclaim in a diligence conversation costs more than every feature we could ship this
quarter. The whole product is "we are the ones you can trust". Getting caught overstating
destroys exactly the thing we sell.

---

## Say this / Never say this

| ✅ Say | ❌ Never say | Why |
|---|---|---|
| "Zero **unsupported** facts by construction" | "Zero hallucination" / "0% error" | The gate guarantees no *fabricated* facts. It does not guarantee recall or slot accuracy. Different claim. |
| "100% source-linked; gate-failed facts quarantined" | "100% accurate" | Facts that fail the gate are quarantined for human review, not silently dropped or included. |
| "Architecturally validated. Clinical validation underway." | "Clinically validated" | Our gold is engineering-curated on 30 MIMIC patients. **No clinician has adjudicated it.** |
| "A pre-read and abstraction accelerator with clinician sign-off" | "Automated RECIST" / "replaces central review" | Track-linking F1 is 0.34–0.44. Human confirmation is the product, not a limitation. |
| "Audit-ready architecture" | "FDA-cleared" / "regulatory-grade" | We have no clearance. Competitors say "regulatory-grade" aspirationally; we will be held to ours. |
| "Oncology RWE: $974M → $3.1B" | "The $20B RWE market" | Analyst scope for the big number spans $2.8B–$24.6B. The specific number signals diligence-readiness. |
| "Synthetic agreement data, labelled as such" | Showing the κ numbers as real | The κ in the app is **synthetic**. It is banner-labelled in the product. Keep it that way. |

---

## The four hard limits

**1. No clinical validation claims.** 30 MIMIC-IV patients, engineering-curated gold, no
Cohen's κ from a real reader. Every artefact in the repo is tagged
`engineering_curated_not_clinician_adjudicated`. That tag is deliberate — do not remove it.

**2. Zero hallucination ≠ zero error.** This distinction will be tested by anyone technical.
The gate proves every fact quotes a real sentence from the real report. It does not prove we
found every finding, or that every slot is right. Full-frame F1 is 0.634.

**3. No autonomous RECIST.** Track linking is the weakest part of the system and we publish
that number rather than hide it. The story is: *this is exactly why a human confirms every
track before RECIST is computed.* That weakness is the product design.

**4. No regulatory implication.** Not cleared, not certified, not approved. "Audit-ready
architecture" is the ceiling.

---

## Turning the weakness into the pitch

Do not hide the 0.34 track F1. Lead with it.

> "Naive linking splits one shrinking liver metastasis into two findings and calls it a new
> lesion — Progressive Disease. One human track-merge recomputes it as Partial Response,
> minus 38.9%. Same data. Opposite treatment decision. That gap is why a clinician confirms
> every track, and why we compute RECIST **only** over confirmed tracks."

That is the demo (`4-proof/demo.md`). It converts our worst number into the reason the
product exists. An investor who hears the weakness from us first stops looking for it.

Same move with the gate-failed rate: **lead with 8%.** *"We quarantine what we cannot
verify."*

---

## Data handling

- **MIMIC report text is under a PhysioNet data use agreement.** It cannot be handed to
  non-credentialed people via a circulating link. Screen-shared demos you drive are fine.
- The synthetic patient `DEMO-NSCLC-01` is safe to show anyone, and every one of its reports
  is stamped `SYNTHETIC DEMONSTRATION REPORT - NOT A REAL PATIENT`.
- Use the synthetic patient by default. Keep the 37-report real patient in reserve for
  driven diligence questions only.

---

## If you are unsure

Say the smaller thing. The evidence ledger in `4-proof/what-is-proven.md` is the list of
statements we can defend line by line. If a claim isn't on it, it isn't ours to make yet.
