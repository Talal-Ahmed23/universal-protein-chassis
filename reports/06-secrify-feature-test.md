# Report 06 — SECRiFY's features on the pairs the chassis failed

**Date:** 2026-12-05
**Script:** `scripts/secrify_features.py` (reproduce with `python -I scripts/secrify_features.py`)
**Status of the chassis score:** UNCHANGED. recall 100% (8/8), precision 57% (8/14),
discrimination 0 of 2. Nothing here is wired into `scripts/chassis_resolve.py`.

## Why this test

`protocol/achievability-and-goal-v2.md` found that SECRiFY (Boone et al., *Nat Commun*
2021, [doi:10.1038/s41467-021-26720-y](https://doi.org/10.1038/s41467-021-26720-y))
screened >10^5 fragments and published **which sequence features carry the
secretability signal**. P1.2 needs a conditional trigger. The cheapest question
was whether those features separate the two differential pairs we scored 0 on.

## The headline result, and it is not the one I expected

**Acid phosphatase P08091 appears in our answers table twice, with opposite
outcomes: PDI overexpression helped it (campaign `pdi-1`), BiP overexpression did
not (campaign `bip-2`).** Same accession, same sequence, identical feature values
to every printed decimal.

This is a **proof by counterexample and it needs only that one row**: a predictor
whose input is the protein sequence alone cannot reproduce both rows. No feature
set fixes it — not SECRiFY's, not any other — because the two rows differ in the
**intervention**, not in the protein.

**Consequence for the plan.** The target is not `P(helped | protein)`. It is
`P(helped | protein, intervention)`. P1.2's trigger must be evaluated per module
with the module's identity as an input, and P2's dataset must be keyed on the
pair. `protocol/masterplan-v1.md` P2.1 already specifies the tuple
`(protein, host, intervention, outcome, magnitude, assay)`, so the dataset shape
was right; what was wrong was the implicit assumption in P2.2 that the *axis* is
a property of the protein.

## The feature results, with their denominators

### The two differential pairs

| feature | bip-1 difference | pdi-2 difference | verdict |
|---|---:|---:|---|
| helix propensity | +0.023 | +0.037 | same direction |
| coil propensity | −0.022 | −0.030 | same direction |
| flexibility | +0.002 | −0.009 | flips |
| side-chain volume | +4.512 | −0.116 | flips |
| fraction D+E | −0.003 | +0.009 | flips |
| net charge | −12.400 | +5.200 | flips |
| length | +146 | +340 | same direction |

Differences are *helped member minus not-helped member*. **3 of 7 agree across
both pairs.** With 2 pairs each feature has a 1-in-2 chance of agreeing by luck,
so the expected number of agreements under no signal at all is 3.5. **This result
is what no signal looks like.** It is not evidence against the features either;
2 pairs cannot be evidence for anything.

### All 17 rows where authors applied a change and reported the result

helped 11, did not help 5, hurt 1.

| feature | helped mean (n=11) | failed mean (n=6) | difference |
|---|---:|---:|---:|
| helix propensity | 1.003 | 0.999 | +0.005 |
| coil propensity | 0.980 | 0.980 | **0.000** |
| flexibility | 0.439 | 0.436 | +0.003 |
| side-chain volume | 66.008 | 64.083 | +1.925 |
| fraction D+E | 0.116 | 0.099 | +0.017 |
| net charge | −4.63 | −9.67 | +5.04 |
| length | 389.5 | 311.5 | +78.0 |

**Coil propensity — the feature SECRiFY reports with the strongest p-value
(1.99e-127) — separates these two groups by 0.000.** No p-values are reported
here: with n=11 against n=6, one protein in both groups, and 11 of 17 rows being
positives because negative results are under-published, a p-value would be worse
than no number.

## A defect in this script, found and fixed during the run

The first version filtered outcomes on the string `"not helped"`. The answers
file writes `not_helped`. **All 5 negative rows were silently dropped** and the
script printed a comparison of 11 helped against 1 hurt, which looked like a
finding. The fix prints any row it cannot classify. The 11-vs-1 table is not in
this report because it was an artefact.

## What this establishes

- **ESTABLISHED:** every feature is computable for all 17 accessions from sequence
  alone, each scale traceable to an AAindex accession and its primary citation,
  read at run time rather than typed from memory. Registered as
  `PRM-aa-helix-propensity`, `PRM-aa-coil-propensity`, `PRM-aa-flexibility`,
  `PRM-aa-sidechain-volume`, all **grade C**.
- **ESTABLISHED, and this is the useful part:** a sequence-only predictor of
  "does a chaperone help" is ruled out by a counterexample already in our own data.
- **NOT ESTABLISHED:** that any of these features predicts anything here. 3 of 7
  agreeing across 2 pairs is the chance expectation.
- **NOT TESTED:** the non-monotonic hypothesis — that chaperones help an
  *intermediate* band of folding difficulty rather than one extreme. That needs
  far more than 17 rows and is the real P2 question.
- **NOT DONE:** SECRiFY's own classifier has not been obtained or rerun. These are
  our features in the directions their paper reports, which is not their model.
- **CAUTION:** SECRiFY screened 50–100 residue fragments with an MFα leader, not
  whole proteins with native signal peptides. Whether the features transfer across
  that difference is untested by them and by us.
