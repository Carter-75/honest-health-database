# Honest Health Database

A verdict database built on honest data only. Every row was independently evidence-checked in a full audit completed 2026-11-29.

## Contents (food only)
Food means all food: human food, pet food, and baby milk / infant formula are all food and are all included. Nothing outside food is published here.
- data/foods.csv: 186 rows (55 APPROVED, 41 CONDITIONAL, 90 BANNED)
- data/ingredients.csv: 219 rows (38 APPROVED, 24 CONDITIONAL, 157 BANNED)
- data/products.csv: 282 rows (32 APPROVED, 28 CONDITIONAL, 222 BANNED)
- Total: 687 verdict rows (updated 2026-12-05 with the sausage sweep and the carnivore mac and cheese build, foods 194 to 196)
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
