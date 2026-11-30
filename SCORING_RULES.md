# Scoring Rules: Honest Data Only

These rules are the score the database runs on. They exist because standard drug, food, and AI discovery systems are not scored on what is actually bad for humans. They are scored on short-term efficacy, stability, cost, and a regulator's dose threshold.

## Evidence tiers

### Tier A: Measured in humans
Something was actually measured in actual people: a lab value, a clinical outcome, a composition analysis of the food as eaten.
Weight: full.

### Tier B: Measured, not in humans
Lab composition data, animal measurements, contamination measurements in the product as sold.
Weight: full for what it measures. A high-dose animal harm finding counts, under the dose principle below.

### Tier C: Human self-report (SELF_REPORT)
What people say a food or ingredient did to them, taken as honest, because most reporters are honest.
Weight: real, and labeled. This tier matters most where no formal source will ever exist:
- Nobody funds a trial of an obvious harm people report over and over (burning, sickness, irritation, a bitter defense taste the body rejects).
- The absence of a published study for that kind of harm is a funding gap, not evidence the harm is absent.
- A repeated self-reported harm pattern can support a BANNED verdict, and the row must say SELF_REPORT is part of its basis, so no reader mistakes it for a measured trial.
- One report alone does not ban anything. A pattern does.

### Tier D: Modeled
Numbers produced by software from assumed inputs: hypothetical meal plans, Monte Carlo estimates, nutrient software with wrong composition inputs.
Weight: none on its own. Modeled numbers quoted as measurements are treated as fake research.

### Tier F: Manufacturer-only
Safety or benefit research funded and run entirely by the company that profits from the ingredient, with restricted data, no independent replication, and no human trial. A regulator no-questions letter that only reviewed that company's own dossier belongs to this tier.
Weight: cannot clear a banned item, however many studies the company itself ran.

## Standing rules

1. Dose principle: if something is bad in large amounts, it is bad in small amounts too, just slower. "No harm shown at permitted levels" does not clear a substance. Dilution does not clear a banned ingredient.
2. Measured beats modeled, always.
3. Irritation is harm. A food that burns, stings, or triggers a defense reaction in the mouth or gut has a harm record, whether or not a journal has published it.
4. Bitterness as a defense signal counts. Plant defense chemicals humans can taste at very low levels are there to stop eating. A non-bitter result only proves below taste threshold, not zero, and rows must say so.
5. Health only. Taste, tradition, marketing, and nutrient marketing claims carry no weight.
6. A banned item stays banned unless the evidence that banned it is itself shown false or fabricated.
7. Every ingredient counts: active, base, carrier, coating, excipient, processing residue. A clean active ingredient in a banned base fails.
7a. Packaging exemption (standing, confirmed 2026-11-30): ordinary plastic packaging alone does not fail an otherwise passing food, because plastic packaging is treated as unavoidable. This exemption is for packaging only. It does not clear plastic as an ingredient or a product form: plastic-bottled water is BANNED, phthalates are BANNED, PTFE / Teflon is BANNED, and approved waters are glass bottle only.
8. Funding check on every study: who paid, and does the payer profit from the conclusion? Paid reviews presented as independent, ghostwriting, and undisclosed industry funding are documented in FAKE_RESEARCH.md and given no weight.
9. Unknown stays unknown. If no honest data exists in any tier, the verdict is not APPROVED. The item is either left out (which means not approved) or marked UNKNOWN with the gap stated.
10. No verdict is anyone's personal ruling. Every verdict is an evidence finding and must be written that way, with its tier and basis stated.

## Verdicts
- APPROVED: passes on Tier A, B, or a settled Tier C record, with no banned constituent.
- CONDITIONAL: passes only under stated conditions, or only in a stated lane (for example the fruit lane or the spice lane). Conditions travel with the verdict.
- BANNED: a harm record in any weighted tier that no honest evidence overturns, or a constituent that is itself banned.
- UNKNOWN: no honest data. Not a pass.
