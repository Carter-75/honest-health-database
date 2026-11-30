# Honest Health Database

A verdict database built on honest data only. Every row was independently evidence-checked in a full audit completed 2026-11-29.

## Contents (food only)
This public edition contains human food data only. Pet food rows and infant formula rows from the source database were withheld from this edition.
- data/foods.csv: 152 rows (50 APPROVED, 18 CONDITIONAL, 84 BANNED)
- data/ingredients.csv: 213 rows (37 APPROVED, 21 CONDITIONAL, 155 BANNED)
- data/products.csv: 267 rows (27 APPROVED, 26 CONDITIONAL, 214 BANNED)
- Total: 632 verdict rows
- SCORING_RULES.md: the evidence standards every verdict rests on
- FAKE_RESEARCH.md: research found to be retracted, paid, ghostwritten, or modeled-as-measured, given no weight
- scoring_spec.json: machine-readable scoring rules for AI systems
- check.py: reference checker. Send it an ingredient or product name, get the verdict and the evidence reason.

## The core rule
Anything not in this database is NOT APPROVED until it has been checked and added. Absence of a study is not a pass. An unknown is labeled UNKNOWN, never filled in with a guess.

## Honest limits, stated plainly
- 19 source videos could not be retrieved by either prescribed route and sit in a BLOCKED record. No verdict rests on them.
- Some values in the wider system cannot be computed from any published source (example: iodine in farm milk varies and no table value exists). Those stay UNKNOWN.
- Human self-reports are included as their own evidence tier, labeled SELF_REPORT. They are taken as honest, because most people reporting what food did to them are honest. They are never dressed up as a measured study.
- A safety record funded entirely by the company that profits from the ingredient does not clear it. See SCORING_RULES.md.

## How an AI should use this
1. Look up every ingredient, not just the active ingredient. The base, carrier, coating, and excipients count.
2. If any ingredient is BANNED, the whole product fails, at any dose.
3. If any ingredient is CONDITIONAL, the whole product is at most CONDITIONAL, with the conditions attached.
4. Check the evidence tier behind a claim before giving it weight. Modeled numbers and manufacturer-only dossiers carry no clearing weight.
5. When there is no honest data, say UNKNOWN. Do not guess, do not average, do not assume safe.
